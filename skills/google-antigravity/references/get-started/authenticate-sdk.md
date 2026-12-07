---
source: https://antigravity.google/docs/install
---

# Authenticate: Antigravity SDK

The Google Antigravity SDK (`google-antigravity`) supports four authentication methods for Python 3.10+ applications.

## Signature / Usage

For endpoint precedence, `GeminiAPIEndpoint`, and `VertexEndpoint` options, see the SDK authentication and SDK overview pages.

1. **Gemini Developer API key**: Export `GEMINI_API_KEY` in your environment (or pass `LocalAgentConfig(api_key="...")`) before initializing `Agent`:

```bash
export GEMINI_API_KEY="your_api_key_here"
```

2. **Gemini Enterprise Agent Platform (Express Mode)**: Pass `vertex=True` with an `api_key` on `LocalAgentConfig` (or configure `VertexEndpoint(api_key="...")` inside `ModelTarget`) to authenticate without setting a Google Cloud project, location, or Application Default Credentials:

```python
from google.antigravity import Agent, LocalAgentConfig

config = LocalAgentConfig(
    vertex=True,
    api_key="your_api_key_here",
)
```

3. **Gemini Enterprise Agent Platform (Standard Mode with ADC)**: Pass `vertex=True` with your Google Cloud `project` and `location` on `LocalAgentConfig` (or configure `VertexEndpoint(project="...", location="...")`) to route requests to a regional endpoint using Application Default Credentials:

```python
from google.antigravity import Agent, LocalAgentConfig

config = LocalAgentConfig(
    vertex=True,
    project="your-gcp-project",
    location="us-central1",
)
```

You can also configure Standard Mode through environment variables (explicit `LocalAgentConfig` arguments take precedence):

```bash
# Either GOOGLE_GENAI_USE_VERTEXAI or GOOGLE_GENAI_USE_ENTERPRISE enables Gemini Enterprise.
export GOOGLE_GENAI_USE_VERTEXAI=True
export GOOGLE_CLOUD_PROJECT="your-gcp-project"
export GOOGLE_CLOUD_LOCATION="us-central1"
gcloud auth application-default login
```

4. **Local models (offline, no API key required)**: Run agents directly on-device using `LiteRTAgentConfig` or connect to a local OpenAI-compatible server (`Ollama`, `LM Studio`, `vLLM`) using `LocalOpenAIAgentConfig`. See the Local models page.

## Notes

- `GEMINI_API_KEY` is the Gemini Developer API key (google-gemini-api skill). The Antigravity SDK is `google-antigravity`, not the Google GenAI SDK.
- Source: https://antigravity.google/docs/install (retrieved 2026-12-07)

## Related

- [Install the SDK](./install-sdk.md)
- [Authenticate the CLI with a Gemini API key](./authenticate-cli-gemini-api-key.md)
