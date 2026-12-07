---
source: https://antigravity.google/docs/sdk/models
---

# Retry and backoff configuration

Control automatic retries of transient model API failures (`ModelAPIRetryConfig`) and malformed model outputs (`ModelOutputRetryConfig`) via `RetryConfig`.

## Signature / Usage

```python
from google.antigravity import (
    LocalAgentConfig,
    ModelAPIRetryConfig,
    ModelOutputRetryConfig,
    RetryConfig,
)

# Custom retry policy for production services
service_config = LocalAgentConfig(
    retry_config=RetryConfig(
        api_retry=ModelAPIRetryConfig(
            max_retries=5,
            initial_sleep_duration_ms=1000,
            exponential_multiplier=2.0,
            jitter_range=0.1,
        ),
        model_output_retry=ModelOutputRetryConfig(max_retries=2),
    ),
)

# High-resilience preset for evaluation suites
benchmark_config = LocalAgentConfig(
    retry_config=RetryConfig.benchmark(),
)
```

## Options / Props

| Class | Field | Type | Description |
| --- | --- | --- | --- |
| `RetryConfig` | `api_retry` | `ModelAPIRetryConfig \| None` | Exponential backoff settings for transient API errors. |
| `RetryConfig` | `model_output_retry` | `ModelOutputRetryConfig \| None` | Retry ceiling for malformed tool calls or `response_schema` validation failures. |
| `ModelAPIRetryConfig` | `max_retries` | `int \| None` | `0` to `4,294,967,295`; pass `0` to fail fast. |
| `ModelAPIRetryConfig` | `initial_sleep_duration_ms` | `int \| None` | Use `> 0` to override the `4,000` ms default. |
| `ModelAPIRetryConfig` | `exponential_multiplier` | `float \| None` | Use `> 0.0` to override the `2.0` default (for example `1.0` for constant backoff). |
| `ModelAPIRetryConfig` | `jitter_range` | `float \| None` | `>= 0.0`. |
| `ModelOutputRetryConfig` | `max_retries` | `int \| None` | `0` to `4,294,967,295`. |

## Notes

- Defaults when `retry_config` is omitted: API retries default to `8` retries (`9` total attempts) with `4,000` ms initial sleep, `2.0` exponential multiplier, and `0.4` jitter range (capped at 4 minutes) for HTTP `429`, `5xx`, and dropped connections. Model output retries default to `4`.
- `RetryConfig.benchmark()` configures `ModelAPIRetryConfig(max_retries=4_294_967_295, initial_sleep_duration_ms=1000)` (max `uint32`, `2^32 - 1`) so transient `429` and `503` throttling does not abort long evaluation runs, leaving `model_output_retry` at its runtime default.
- `LocalAgentConfig.retry_config` is `None` by default (8 API / 4 output retries).
- Source: https://antigravity.google/docs/sdk/models (retrieved 2026-12-07)

## Related

- [structured-output.md](./structured-output.md)
- [evals.md](./evals.md)
- [config-presets.md](./config-presets.md)
