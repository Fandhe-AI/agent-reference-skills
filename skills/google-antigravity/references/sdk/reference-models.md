---
source: https://antigravity.google/docs/sdk/reference
---

# API reference: models, endpoints, and retries

Defined in `google.antigravity.models` and re-exported from `google.antigravity` and `google.antigravity.types` (constants `DEFAULT_MODEL` and `DEFAULT_IMAGE_GENERATION_MODEL` live in `google.antigravity.models`).

## Signature / Usage

```python
RetryConfig.benchmark() -> RetryConfig
```

## Options / Props

| Symbol | Definition / Fields | Description |
| --- | --- | --- |
| `DEFAULT_MODEL` | `"gemini-4-hydrogen"` | Default text generation model on `LocalAgentConfig`. |
| `DEFAULT_IMAGE_GENERATION_MODEL` | `"gemini-3.1-flash-lite-image"` | Default image generation model on `LocalAgentConfig`. |
| `ModelTarget` | `name: str \| None = None`, `types: list[ModelType] = [ModelType.TEXT]`, `endpoint: ModelEndpoint \| None = None` | Associates a model name and modalities with an authentication endpoint. |
| `ModelType` | `TEXT = "text"`, `IMAGE = "image"` | Model purpose discriminator enum. |
| `ModelEndpoint` | `base_url: str \| None = None`, `http_headers: dict[str, str] \| None = None`, `validate_endpoint() -> None` | Abstract base class for model endpoints. |
| `GeminiAPIEndpoint` | `api_key: str \| None = None`, `options: GeminiModelOptions \| None = None`, `base_url=None`, `http_headers=None` | Gemini Developer API endpoint (requires `api_key` or `GEMINI_API_KEY` unless `base_url` is set). |
| `VertexEndpoint` | `project: str \| None = None`, `location: str \| None = None`, `api_key: str \| None = None`, `options: GeminiModelOptions \| None = None`, `base_url=None`, `http_headers=None` | Gemini Enterprise (Vertex AI) endpoint. Supports Express Mode (`api_key`), Standard Mode (`project` + `location` with ADC), or custom `base_url` proxy (`api_key` and `project`/`location` are mutually exclusive when `base_url` is unset). |
| `GeminiModelOptions` | `thinking_level: ThinkingLevel \| None = None`, `service_tier: ServiceTier \| None = None`, `max_output_tokens: int \| None = None` | Gemini generation options (`max_output_tokens` in `(0, 2^31 - 1]`; uses the model's registered output limit or falls back to `65535`). |
| `ThinkingLevel` | `MINIMAL = "minimal"`, `LOW = "low"`, `MEDIUM = "medium"`, `HIGH = "high"`, `EXTRA_HIGH = "xhigh"` | Reasoning depth enum for thinking-capable Gemini models. |
| `ServiceTier` | `STANDARD = "standard"`, `PRIORITY = "priority"`, `FLEX = "flex"` | Inference compute tier enum. |
| `RetryConfig` | `api_retry: ModelAPIRetryConfig \| None = None`, `model_output_retry: ModelOutputRetryConfig \| None = None`, `RetryConfig.benchmark() -> RetryConfig` | Combined retry configuration. `benchmark()` sets `max_retries=4294967295` and `initial_sleep_duration_ms=1000`. Runtime defaults: 8 API retries (`4000` ms initial sleep, `2.0` multiplier, `0.4` jitter) and 4 output retries. |
| `ModelAPIRetryConfig` | `max_retries: int \| None = None`, `initial_sleep_duration_ms: int \| None = None`, `exponential_multiplier: float \| None = None`, `jitter_range: float \| None = None` | Exponential backoff settings for transient API errors (non-negative). |
| `ModelOutputRetryConfig` | `max_retries: int \| None = None` | Retry ceiling (`>= 0`) for malformed tool calls or `response_schema` validation failures. |

## Notes

- Source: https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [models-and-targets.md](./models-and-targets.md)
- [gemini-model-options.md](./gemini-model-options.md)
- [retry-config.md](./retry-config.md)
