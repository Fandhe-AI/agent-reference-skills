---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models
---

# Models on Agent Platform: documentation index

Agent Platform provides Google first-party models, partner models, and open-weights models. This page is an index of documentation organized by getting started, Model Garden, model types, access options, capabilities, customization, evaluation, safety, and consumption options.

## Signature / Usage

For Agent Platform, set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` and configure ADC ([sdks-overview.md](./sdks-overview.md), [gcp-auth.md](./gcp-auth.md)); unless it or `GOOGLE_GENAI_USE_VERTEXAI` selects Agent Platform, google-genai 3.6.1 raises an error, or calls the Gemini Developer API if a Gemini API key is set.

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (the quickstart call to a Google model with the Google Gen AI SDK for Python):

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

- Get started: Quickstart, start calling APIs on the platform (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start); Get an API key (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys); Set up Authentication, configure application default credentials (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth); Google GenAI Libraries for major programming languages (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries).
- Model Garden, a centralized location to discover, test, and deploy first-party, partner, and open-source models: Overview of Model Garden (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models); Use Models in Model Garden (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models); Quickstart (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/quickstart); Deploy Open Models from Model Garden to endpoints (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-model-garden).
- Model types: Google Models, including Gemini, Gemma, Veo, and Lyria (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models); Partner Models such as Anthropic Claude, Grok, and Mistral AI (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models); Open Models such as DeepSeek, Llama, and Qwen (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/choose-serving-option).
- Model access and deployment: Model as a Service (MaaS), managed APIs for partner and open models without managing infrastructure (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models); Model Garden.
- Model capabilities: Long Context (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/long-context); Thinking Models (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking); Computer Use (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/computer-use); Bounding Box Detection (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/bounding-box-detection).
- Model customization (tuning), all linked to https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning: Tune Models Overview; Gemini Supervised Tuning; Gemini Preference Tuning (human feedback or preference data); Gemini Reinforcement Learning Fine-Tuning (reward functions); Tune Embeddings (text or multimodal embeddings).
- Model evaluation: Evaluation Overview, the Gen AI evaluation service including adaptive rubrics (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview); Run Evaluation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation); Evaluation using Console (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-console); Evaluation using SDK (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk).
- Safety and security: Safety Overview (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/safety-overview); Responsible AI (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai); Abuse Monitoring (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring).
- Consumption options: Flex Pay-as-you-go (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/flex-paygo); Priority Pay-as-you-go (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/priority-paygo); Standard Pay-as-you-go (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/standard-paygo).
- Claude models listed under Partner Models: Claude-specific API behavior is in the `anthropic-*` skills. Google Cloud enablement, authentication, and endpoint examples are in `model-garden-open-partner-models/control-model-access.md` and `use-partner-models.md` of this skill.
- The source page has no code block; the snippet is borrowed from the SDK overview page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [beginners-guide.md](./beginners-guide.md)
- [api-keys.md](./api-keys.md)
- [gcp-auth.md](./gcp-auth.md)
- [libraries.md](./libraries.md)
