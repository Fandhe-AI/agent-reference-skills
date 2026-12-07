---
source: https://antigravity.google/docs/sdk/authentication
---

# Environment variables

The 8 environment variables read directly by the Python SDK, in addition to standard Google Cloud ADC variables such as `GOOGLE_APPLICATION_CREDENTIALS` in Standard Mode.

## Signature / Usage

```bash
export GOOGLE_GENAI_USE_VERTEXAI=True  # Or: export GOOGLE_GENAI_USE_ENTERPRISE=True
export GOOGLE_CLOUD_PROJECT="your-gcp-project"
export GOOGLE_CLOUD_LOCATION="us-central1"
```

## Options / Props

| Variable | Accepted values | Used by | Description |
| --- | --- | --- | --- |
| `GEMINI_API_KEY` | API key string | `GeminiAPIEndpoint`, `LocalAgentConfig` | Default API key for the Gemini Developer API when `api_key` is not passed in code. |
| `GOOGLE_GEMINI_BASE_URL` | URL string (or `""` in `config.env` to clear) | `LocalConnectionStrategy` (`GeminiAPIEndpoint`) | Populates empty `GeminiAPIEndpoint.base_url` fields. `config.env` overrides `os.environ`, and an explicit `endpoint.base_url` overrides both. Does not apply to `VertexEndpoint`. |
| `GOOGLE_GENAI_USE_VERTEXAI` | `"true"` or `"1"` (case-insensitive) | `LocalAgentConfig` | Sets `vertex=True` when `vertex` is not passed explicitly, switching the default endpoint to `VertexEndpoint`. |
| `GOOGLE_GENAI_USE_ENTERPRISE` | `"true"` or `"1"` (case-insensitive) | `LocalAgentConfig` | Alias for `GOOGLE_GENAI_USE_VERTEXAI` that sets `vertex=True` for Gemini Enterprise Agent Platform when `vertex` is omitted. |
| `GOOGLE_CLOUD_PROJECT` | Google Cloud project ID | `VertexEndpoint` | Populates `VertexEndpoint.project` in Standard Mode when neither `project`, `api_key`, nor `base_url` is specified. |
| `GOOGLE_CLOUD_LOCATION` | Region (for example, `"us-central1"` or `"global"`) | `VertexEndpoint` | Populates `VertexEndpoint.location` in Standard Mode when neither `location`, `api_key`, nor `base_url` is specified. |
| `ANTIGRAVITY_HARNESS_PATH` | File path to `localharness` | `LocalConnectionStrategy` | Overrides automatic wheel discovery of the `localharness` binary. Checked in `config.env` first, then `os.environ`. |
| `ANTIGRAVITY_ALLOW_CPU` | `"1"` | `LiteRTConnectionStrategy` | Suppresses the startup warning when running `LiteRTAgentConfig` on a host without verified Metal or CUDA GPU acceleration. |

## Notes

- Except for `GOOGLE_GEMINI_BASE_URL` and `ANTIGRAVITY_HARNESS_PATH`, these variables are validated from `os.environ` rather than `config.env` (pass `api_key=...` instead of setting `env={"GEMINI_API_KEY": ...}`).
- The API reference page adds: `GEMINI_API_KEY` is also required by `localharness` at runtime when `GeminiAPIEndpoint(base_url=...)` is set without `api_key`; `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION` are ignored when `api_key` or `base_url` is set; explicit keyword arguments always take precedence over environment variables.
- Source: https://antigravity.google/docs/sdk/authentication and https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [authentication.md](./authentication.md)
- [troubleshooting.md](./troubleshooting.md)
