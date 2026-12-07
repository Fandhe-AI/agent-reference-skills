---
source: https://antigravity.google/docs/sdk/models
---

# GeminiModelOptions (thinking level, service tier, output tokens)

Attach `GeminiModelOptions` to `GeminiAPIEndpoint(options=...)` or `VertexEndpoint(options=...)` to control thinking depth, inference service tier, and per-step output token limits.

## Signature / Usage

```python
    config = LocalAgentConfig(
        model=ModelTarget(
            name="gemini-4-hydrogen",
            endpoint=GeminiAPIEndpoint(
                options=GeminiModelOptions(
                    thinking_level=ThinkingLevel.MEDIUM,
                    service_tier=ServiceTier.PRIORITY,
                    max_output_tokens=100_000,
                ),
            ),
        ),
    )
```

```python
        usage = response.usage_metadata
        if usage and usage.service_tier == ServiceTier.STANDARD:
            print("Note: request fell back from PRIORITY to STANDARD tier.")
```

## Options / Props

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `thinking_level` | `ThinkingLevel` or `None` | `None` (model default) | Amount of extended reasoning performed before responding. |
| `service_tier` | `ServiceTier` or `None` | `None` (backend default) | Compute queue priority and rate-limit fallback tier. |
| `max_output_tokens` | `int` or `None` | `None` (`65,535` fallback default) | Maximum output tokens per model step (`0 < n <= 2,147,483,647`). |

### Thinking levels

| Enum member | Wire value | Typical use |
| --- | --- | --- |
| `ThinkingLevel.MINIMAL` | `"minimal"` | Lowest latency for straightforward lookups and routing. |
| `ThinkingLevel.LOW` | `"low"` | Light reasoning for fast interactive turns. |
| `ThinkingLevel.MEDIUM` | `"medium"` | Balanced latency and depth for everyday coding tasks. |
| `ThinkingLevel.HIGH` | `"high"` | Deep multi-step planning, debugging, and `.eval()` benchmarks. |
| `ThinkingLevel.EXTRA_HIGH` | `"xhigh"` | Maximum reasoning budget for the hardest tasks on supported models. |

### Service tiers

| Enum member | Wire value | Description |
| --- | --- | --- |
| `ServiceTier.STANDARD` | `"standard"` | Standard on-demand processing. |
| `ServiceTier.PRIORITY` | `"priority"` | High-priority compute queue for low, predictable latency (billed at Priority tier rates). |
| `ServiceTier.FLEX` | `"flex"` | Flexible processing tier for latency-tolerant batch or background workloads. |

## Notes

- When traffic on `ServiceTier.PRIORITY` exceeds dynamic rate limits, the backend can serve overflow requests on `ServiceTier.STANDARD` (billed at standard rates) instead of failing with HTTP `429` or `503`. Inspect `response.usage_metadata.service_tier` after the turn to see which tier served the request.
- When `max_output_tokens` is `None`, the local runtime uses the model's registered output limit when known, otherwise `65,535` output tokens per step (including for `gemini-4-hydrogen`). Set any positive 32-bit signed integer (`1` through `2,147,483,647`) to lower the ceiling or to allow decodes above 64k tokens on models that support larger limits.
- Thinking levels guide: https://aistudio.google.com/docs/thinking#thinking-levels. Priority Inference: https://ai.google.dev/gemini-api/docs/priority-inference. Runnable example: `prioritized_inference.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/models (retrieved 2026-12-07)

## Related

- [models-and-targets.md](./models-and-targets.md)
- [retry-config.md](./retry-config.md)
- [config-presets.md](./config-presets.md)
