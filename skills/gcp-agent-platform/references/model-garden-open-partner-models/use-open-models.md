---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models
---

# Use Open Models (MaaS)

Agent Platform supports a curated list of open models as managed, serverless APIs (model as a service, MaaS). Requests still go to Agent Platform endpoints; no infrastructure is provisioned. Before use, grant user access to open models.

## Signature / Usage

Call a managed open model through the OpenAI-compatible Chat Completions API (borrowed example). `OpenAI()` alone does not use Application Default Credentials, so this client gets an access token from them and sets `base_url`. The token lasts 1 hour by default; for long-running use, take the refreshing client in [call-open-model-apis.md](./call-open-model-apis.md). The `base_url` is fixed to the `global` location; for a region, use the regional form in [call-open-model-apis.md](./call-open-model-apis.md).

Adapted (not in the official docs): combines the official client setup, with its `ENDPOINT_ID` written as `openapi`, and the sample call, in place of `client = OpenAI()`; `locations/global` is written directly instead of `{location}`, so the host and path cannot disagree (Notes).

```python
import openai

from google.auth import default
import google.auth.transport.requests

# TODO(developer): Update and un-comment below lines
# project_id = "PROJECT_ID"

# Programmatically get an access token
credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
credentials.refresh(google.auth.transport.requests.Request())
# Note: the credential lives for 1 hour by default (https://cloud.google.com/docs/authentication/token-types#at-lifetime); after expiration, it must be refreshed.

# OpenAI Client
client = openai.OpenAI(
    base_url=f"https://aiplatform.googleapis.com/v1/projects/{project_id}/locations/global/endpoints/openapi",
    api_key=credentials.token,
)

completion = client.chat.completions.create(
    model="MODEL",
    messages=[{"role": "ROLE", "content": "CONTENT"}],
    max_tokens=MAX_OUTPUT_TOKENS,
    stream=False,
)
print(completion.choices[0].message)
```

## Options / Props

### Open models offered as managed APIs (Model Garden MaaS)

| Model name | Modality | Description |
|---|---|---|
| DeepSeek-V4.1-Flash | Language, Vision, Code | DeepSeek's multimodal Mixture-of-Experts model for agentic and coding tasks, with a 1M-token context window. |
| Gemma 4 26B A4B IT | Language, Vision | Google's family of open models built by Google DeepMind. |
| GLM 5.2 | Language, Code | GLM's model for long-horizon agentic and coding tasks, with a 1M-token context window. |
| gpt-oss 120B | Language | A 120B model that offers high performance on reasoning tasks. |
| Llama 4 Maverick 17B-128E | Language, Vision | The largest Llama 4 model that has coding, reasoning, and image capabilities. Llama 4 Maverick 17B-128E is a multimodal model that uses the Mixture-of-Experts (MoE) architecture and early fusion. |
| Llama 4 Scout 17B-16E | Language, Vision | Llama 4 Scout 17B-16E delivers high-performance results for its size class, outperforming other open and proprietary models on several benchmarks. Llama 4 Scout 17B-16E is a multimodal model that uses the Mixture-of-Experts (MoE) architecture and early fusion. |

### Context caching (Preview): supported models

| Model ID |
|---|
| `deepseek-v4.1-flash-maas` |
| `gemma-4-26b-a4b-it-maas` |
| `glm-5.2-maas` |

## Notes

- Context caching is Preview ("Pre-GA Offerings Terms" apply; Pre-GA features are available "as is" and might have limited support). It is enabled for pay-as-you-go traffic only; Provisioned Throughput and batch inference aren't supported.
- Only implicit caching is supported: automatic, enabled by default in all Google Cloud projects, with a 90% discount on cached tokens compared to standard input tokens on cache hits. You don't define or call caches explicitly.
- Caching requests must contain a minimum of 4096 tokens (this minimum is subject to change during Preview). The `cachedContentTokenCount` field in the response metadata shows the cached part of the input. Cache hits aren't guaranteed; to improve the chance, put large and common content at the beginning of the prompt and send requests with a similar prefix in a short time.
- Compliance: Agent Platform generative AI certifications continue to apply. Data is stored at rest within the selected region or multi-region; processing regionalization may vary (see "Data residency for open models"). Prompts and responses are not shared with third parties.
- The source's Llama 4 Scout row links to the Maverick model card (`llama-4-maverick-17b-128e-instruct-maas`); verify the Scout model ID on its own card.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/call-open-model-apis
- Adapted from the official docs: the client setup is from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials (retrieved 2026-11-24; CC BY 4.0, code samples Apache 2.0), because `OpenAI()` alone raises `OpenAIError` without `OPENAI_API_KEY` and sends any key that is set to the configured URL (openai 3.58.0, measured with an in-memory transport).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/use-open-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the official client sample uses the host `aiplatform.googleapis.com` with `locations/{location}` and `location = "global"`, so changing `location` would change only the path. The official OpenAI authentication page's regional example uses `https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/endpoints/openapi` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/auth-and-credentials, retrieved 2026-11-24), and the retrieved docs do not show a single-region host with `/v1/` on `endpoints/openapi`, so this sample is fixed to `global`.

## Related

- [grant-access-open-models.md](./grant-access-open-models.md)
- [call-open-model-apis.md](./call-open-model-apis.md)
- [use-partner-models.md](./use-partner-models.md)
