---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/beginners-guide
---

# Beginner's guide to generative AI on Agent Platform

Introduces the core generative AI technologies and how they fit together on Agent Platform: prompt, foundation models, model customization, access to external information, citation check, safety filters, and response. Gemini is Google's family of multimodal models.

## Signature / Usage

For Agent Platform, set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` and configure ADC ([sdks-overview.md](./sdks-overview.md), [gcp-auth.md](./gcp-auth.md)); unless it or `GOOGLE_GENAI_USE_VERTEXAI` selects Agent Platform, google-genai 3.6.1 raises an error, or calls the Gemini Developer API if a Gemini API key is set.

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (quickstart with the Google Gen AI SDK for Python):

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="How does AI work?",
)
print(response.text)
```

## Notes

- Prompt: the workflow starts with a natural language request that can contain text, images, videos, audio, documents, and other modalities; Agent Studio offers a prompt management tool.
- Foundation models: prompts are sent to foundation models accessible through a managed API, including the Gemini API (advanced reasoning, multiturn chat, code generation, and multimodal prompts); Google, open, and partner models are in Model Garden.
- Model customization: model tuning lets you simplify prompts and reduce cost and latency; model evaluation tools assess the tuned model, which can then be deployed to an endpoint.
- Access external information: grounding (a source of truth such as your own data or web search), RAG (external knowledge sources such as documents and databases), and function calling (external APIs for real-time information).
- Citation check: if a significant amount of the response text comes from a particular source, that source is added to the citation metadata.
- Responsible AI and safety: the prompt and response are checked against safety categories; if a threshold is exceeded the response is blocked and, in the source's words, the platform "returns a fallback response". What the API returns is block information, not a substitute answer: a blocked prompt has `promptFeedback` and no `candidates`; a blocked response has a candidate with `finishReason` and no `content`. A message shown to your users in its place is one your application supplies (Notes).
- Response: returned all at once, or progressively with streaming.
- The source page has no code block; the snippet is borrowed from the SDK overview page and shows the "Generate text using the Agent Platform Gemini API" quickstart path.
- Quickstarts listed by the source: generate text with the Agent Platform Gemini API (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start) and generate an image with Gemini (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-1-flash-image).
- Source inconsistency: this page says "the response is blocked and Gemini Enterprise Agent Platform returns a fallback response" and links that phrase to https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/process-blocked-responses#when-blocked (retrieved 2026-11-21). That section lists only the `promptFeedback`, `candidates`, `content` and `finishReason` fields and describes no substitute answer text.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/beginners-guide (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [models-overview.md](./models-overview.md)
- [sdks-overview.md](./sdks-overview.md)
