---
source: https://docs.grok.com/developers/community/google-cloud-vertex-ai
---

# Google Cloud Vertex AI

Access SpaceXSI’s Grok models through Google Cloud’s managed platform (Vertex AI / Gemini Enterprise Agent Platform) as a partner model through the OpenAI-compatible API, enabled through Model Garden.

## Signature / Usage

```bash
gcloud auth application-default login
gcloud config set project YOUR_PROJECT_ID
```

```bash
gcloud services enable aiplatform.googleapis.com
```

```bash
pip install -U openai google-cloud-aiplatform
```

```bash
export OPENAI_BASE_URL="https://YOUR_VERTEX_ENDPOINT"
```

Adapted (not in the official docs): the client gets an access token from Application Default Credentials and passes it as `api_key`, because `OpenAI()` does not read ADC.

```python
import google.auth
import google.auth.transport.requests
from openai import OpenAI

credentials, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

client = OpenAI(api_key=credentials.token)

response = client.responses.create(
    model="xai/grok-4.7",
    input="Explain the advantages of using Grok for agentic workflows with parallel tool calling.",
    max_output_tokens=800,
)

print(response.output_text)
```

Adapted (not in the official docs): the client gets an access token from Application Default Credentials and passes it as `api_key`, because `OpenAI()` does not read ADC.

```python
import google.auth
import google.auth.transport.requests
from openai import OpenAI

credentials, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())

client = OpenAI(api_key=credentials.token)

response = client.chat.completions.create(
    model="xai/grok-4.7",
    messages=[
        {
            "role": "user",
            "content": "Which city has a higher temperature right now, Boston or New Delhi, and by how much in Fahrenheit?",
        }
    ],
    tools=[
        {
            "type": "function",
            "function": {
                "name": "get_current_weather",
                "description": "Get the current weather in a given location",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "The city and state, e.g., San Francisco, CA",
                        },
                        "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
                    },
                    "required": ["location"],
                },
            },
        }
    ],
    tool_choice="auto",
)

print(response.choices[0].message.content)
```

## Options / Props

| Issue | What to check |
| --- | --- |
| Authentication errors | Run `gcloud auth application-default login` and verify project permissions. |
| Model not found | Confirm the model is enabled in Model Garden and use the exact `xai/...` ID. |
| Quota exceeded | Check quotas in the Google Cloud console and request increases as needed. |
| Endpoint / base URL issues | Use the exact endpoint or environment variable from the model card or Google documentation. |

## Notes

### Prerequisites

- An active Google Cloud Platform (GCP) project with billing enabled.
- Permissions to enable APIs and access Model Garden, such as the Vertex AI User or Project Editor role.
- The `aiplatform.googleapis.com` API, or equivalent Agent Platform API, enabled in your project.
- Google Cloud CLI (`gcloud`) installed and authenticated for Application Default Credentials (ADC).

### Enable Grok models in Model Garden

1. Go to the Google Cloud Console Model Garden, or search for “Model Garden” in the console.
2. Search for “Grok”, or browse by publisher xAI.
3. Select the desired Grok model, such as Grok 4.2 or Grok 4.3.
4. Review the model card for capabilities, quotas, pricing, and regions.
5. Click **Enable** or **Deploy / request access** if prompted.
6. Once enabled, the model becomes available for API calls.

Use the model ID shown in Model Garden. Vertex model names may use a publisher prefix, for example `xai/grok-4.7`. Model availability generally matches the Grok API, subject to Google Cloud regional availability and quotas.

### Authentication and calls

- Grok on Vertex uses the OpenAI-compatible interface; use the standard `openai` Python library.
- Use Application Default Credentials. You may need to set the Vertex/OpenAI-compatible base URL or endpoint with an environment variable or directly in the client. Use the exact endpoint from the model card or Google documentation for the Agent Platform.
- Streaming is supported on both interfaces. Grok excels at tool use and parallel function calling across the Responses API and Chat Completions interfaces; define clear, strict schemas.

### Data retention and compliance

Data retention and processing for Grok models on Google Cloud are governed by Google Cloud Vertex AI policies. Many deployments support Zero Data Retention (ZDR) options. Review the specific model card and your organization’s Google Cloud data governance settings. Activity logging can be enabled with Vertex AI request-response logging.

### Feature support

Responses API and Chat Completions; function calling and tool use, including parallel function calling; reasoning modes / extended thinking; structured outputs / JSON mode; streaming; fixed quotas and committed use discounts through Google Cloud. Context windows vary by model; check the model card in Model Garden.

### Endpoints

- **Global endpoints:** maximum availability with dynamic routing; recommended for most use cases.
- **Regional endpoints:** routing through specific regions for strict compliance requirements.

### Best practices

- Prefer Application Default Credentials and IAM roles over long-lived keys. Use service accounts for production workloads.
- Monitor usage in Google Cloud Billing and Quotas pages. Enable request logging and integrate with Google Cloud Monitoring / Logging.
- When migrating from the direct Grok API, update the base URL, client configuration, and model prefix. Most prompts and tool definitions transfer with minimal changes.

- Adapted from the official docs: the source creates the client with `OpenAI()` and the comment "Uses ADC / env vars automatically", but the OpenAI Python SDK does not read Application Default Credentials, so both examples fetch an ADC access token with `google.auth.default()` + `credentials.refresh()` and pass `credentials.token` as `api_key` (the base URL still comes from `OPENAI_BASE_URL` as in the source). The token is short-lived; refresh it and recreate the client in long-running processes.
- This page covers Grok served through Google Cloud; Google's own Gemini models are covered by gcp-agent-platform and google-gemini-api.
- Source: https://docs.grok.com/developers/community/google-cloud-vertex-ai (retrieved 2026-12-07)

## Related

- [Community integrations](./community-integrations.md)
- [Microsoft Foundry](./microsoft-foundry.md)
