---
source: https://antigravity.google/docs/sdk/authentication
---

# Authentication

The SDK supports four authentication paths: the Gemini Developer API, Gemini Enterprise Agent Platform (formerly Vertex AI) in Express Mode or Standard Mode, and offline local inference with no credentials.

## Signature / Usage

```bash
export GEMINI_API_KEY="your_gemini_api_key"
```

```python
config = LocalAgentConfig(api_key=secret_api_key)
```

### Gemini Enterprise Express Mode

```python
    config = LocalAgentConfig(
        vertex=True,
        api_key=os.environ["VERTEX_API_KEY"],
    )
```

### Gemini Enterprise Standard Mode (ADC)

```bash
gcloud auth application-default login
```

```python
    config = LocalAgentConfig(
        vertex=True,
        project="your-gcp-project",
        location="us-central1",
    )
```

```bash
export GOOGLE_GENAI_USE_VERTEXAI=True  # Or: export GOOGLE_GENAI_USE_ENTERPRISE=True
export GOOGLE_CLOUD_PROJECT="your-gcp-project"
export GOOGLE_CLOUD_LOCATION="us-central1"
```

### Custom gateway with `GeminiAPIEndpoint`

```python
endpoint = GeminiAPIEndpoint(
    api_key=secret_api_key,  # Omit to fall back to GEMINI_API_KEY
    base_url="https://my-gemini-gateway.example.com",
    http_headers={"X-Client-Env": "staging"},
    options=GeminiModelOptions(thinking_level=ThinkingLevel.HIGH),
)
```

### Custom gateway with `VertexEndpoint`

```python
gateway_endpoint = VertexEndpoint(
    base_url="https://ai-gateway.internal.example.com/vertex",
    http_headers={"Authorization": f"Bearer {gateway_token}"},
)
```

### Local and offline

```python
# Managed on-device LiteRT checkpoint (no API key)
litert_config = LiteRTAgentConfig(
    model_path=os.path.expanduser(
        "~/.litert-lm/models/gemma4-26b/model.litertlm"
    ),
)
```

## Options / Props

| Path | Config or endpoint | Required credentials | Best for |
| --- | --- | --- | --- |
| Gemini Developer API (default) | `LocalAgentConfig()` or `GeminiAPIEndpoint` | `GEMINI_API_KEY` env var or `api_key="..."` | Fast prototyping, personal projects, and Google AI Studio keys. |
| Gemini Enterprise Express Mode | `LocalAgentConfig(vertex=True, api_key=...)` or `VertexEndpoint(api_key=...)` | Gemini Enterprise / Vertex AI API key | Quick Gemini Enterprise setup without a Google Cloud project, region, or ADC. |
| Gemini Enterprise Standard Mode | `LocalAgentConfig(vertex=True, project=..., location=...)` or `VertexEndpoint(project=..., location=...)` | Application Default Credentials (ADC), `project`, and `location` | Production Google Cloud workloads, IAM governance, and regional endpoints. |
| Local and offline models | `LiteRTAgentConfig` or `LocalOpenAIAgentConfig` | None (local `.litertlm` file or local `base_url`) | On-device, air-gapped, and zero-key inference with Gemma 4, Ollama, LM Studio, or vLLM. |

## Notes

- In all cloud modes, explicit Python keyword arguments take precedence over environment variables. Environment variables are listed in [environment-variables.md](https://antigravity.google/docs/sdk/authentication).
- If neither `api_key` nor `GEMINI_API_KEY` is set, starting the agent fails with `AntigravityValidationError` (or `RuntimeError` during runtime initialization if `GeminiAPIEndpoint(base_url=...)` bypassed client-side validation).
- `GOOGLE_GEMINI_BASE_URL` precedence: explicit `GeminiAPIEndpoint(base_url=...)` > `config.env["GOOGLE_GEMINI_BASE_URL"]` > `os.environ["GOOGLE_GEMINI_BASE_URL"]`. An explicit `base_url` skips Python's preflight key validator, but `localharness` still requires a non-empty `api_key` or `GEMINI_API_KEY` at session start (pass your gateway key or a placeholder if your proxy authenticates with `http_headers`, or use `VertexEndpoint(base_url=...)` for gateways without an API key). `GOOGLE_GEMINI_BASE_URL` does not affect `VertexEndpoint`.
- Express Mode: the SDK does not read `VERTEX_API_KEY` from `os.environ` automatically; pass the key explicitly to `api_key`.
- `api_key` and `project`/`location` are mutually exclusive on direct Gemini Enterprise connections (no `base_url`); passing both raises `AntigravityValidationError`. With a custom `base_url` on `VertexEndpoint`, combining them is permitted. When `api_key` is set without `base_url`, `VertexEndpoint` ignores ambient `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`.
- Standard Mode: both `project` and `location` must be present (arguments or environment) unless `api_key` or a custom `base_url` is set. In Google Cloud runtimes (Cloud Run, GKE Workload Identity, Compute Engine) or CI with Workload Identity Federation, ADC discovers credentials without running `gcloud`.
- With `base_url` on `VertexEndpoint`, the SDK skips auto-populating `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`. Configure both `ModelType.TEXT` and `ModelType.IMAGE` targets in `models`: overriding `model` alone still appends and validates the default `ModelType.IMAGE` target at session start, even when `BuiltinTools.GENERATE_IMAGE` is disabled.
- Security best practices: keep secrets out of source code; prefer ADC in production and CI; the `localharness` subprocess (and `run_command` calls) inherits `os.environ` merged with `config.env`; pass explicit `vertex=False` if your code must target the Gemini Developer API even when `GOOGLE_GENAI_USE_VERTEXAI` or `GOOGLE_GENAI_USE_ENTERPRISE` is exported.
- This is the Antigravity SDK's own auth layer for Gemini; the Gemini Developer API itself is covered by the google-gemini-api skill.
- Source: https://antigravity.google/docs/sdk/authentication (retrieved 2026-12-07)

## Related

- [environment-variables.md](https://antigravity.google/docs/sdk/authentication)
- [models-and-targets.md](https://antigravity.google/docs/sdk/models)
- [local-models-litert.md](https://antigravity.google/docs/sdk/local-models)
