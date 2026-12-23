---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/09_error_handling.ipynb
---

# Errors and retry

Errors use an OpenAI-style envelope `{"error": {"message", "type", "param", "code"}}`; retry only the transient classes.

## Signature / Usage

```python
from openai import BadRequestError

try:
    # n must be 1; this is a malformed request
    client.chat.completions.create(
        model="muse-spark-1.3",
        messages=[{"role": "user", "content": "hi"}],
        n=2,
    )
except BadRequestError as exc:
    body = exc.body or {}
    print("status_code:", exc.status_code)
    print("type:", body.get("type"))
    print("param:", body.get("param"))
    print("message:", body.get("message"))
```

Retry with exponential backoff and jitter, and re-raise client errors:

```python
RETRYABLE = (RateLimitError, APITimeoutError, APIConnectionError)


def complete_with_retry(messages, *, max_retries=5, **kwargs):
    """Retry 429 / 5xx / timeout with exponential backoff and jitter; surface the rest."""
    if max_retries < 1:
        raise ValueError("max_retries must be at least 1")
    delay = 0.5
    for attempt in range(max_retries):
        try:
            return client.chat.completions.create(
                model="muse-spark-1.3", messages=messages, **kwargs
            )
        except RETRYABLE as exc:
            if attempt == max_retries - 1:
                raise
            wait = delay * (2**attempt) + random.uniform(0, 0.5)
            print(f"transient {type(exc).__name__}; retrying in {wait:.1f}s")
            time.sleep(wait)
        except APIStatusError as exc:
            if exc.status_code >= 500 and attempt < max_retries - 1:
                wait = delay * (2**attempt) + random.uniform(0, 0.5)
                print(f"server error {exc.status_code}; retrying in {wait:.1f}s")
                time.sleep(wait)
                continue
            raise  # 4xx: not retryable
```

A circuit breaker stops calls after repeated failures:

```python
class CircuitBreaker:
    """Open after `threshold` consecutive failures; allow one trial call after `cooldown`."""

    def __init__(self, threshold=3, cooldown=30.0):
        self.threshold = threshold
        self.cooldown = cooldown
        self.failures = 0
        self.opened_at = None

    def allow(self):
        if self.opened_at is None:
            return True
        if time.monotonic() - self.opened_at >= self.cooldown:
            # Half-open: let one trial call through. `failures` stays at the
            # threshold, so a failed trial re-opens the circuit immediately; a
            # successful trial calls record(ok=True), which resets the count.
            self.opened_at = None
            return True
        return False

    def record(self, *, ok):
        if ok:
            self.failures = 0
        else:
            self.failures += 1
            if self.failures >= self.threshold:
                self.opened_at = time.monotonic()
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Status | Exception | Retry |
| --- | --- | --- |
| 429 | `RateLimitError` | Yes, with backoff |
| 500-599 | `APIStatusError` | Yes, with backoff |
| timeout / connection | `APITimeoutError`, `APIConnectionError` | Yes, with backoff |
| 400 | `BadRequestError` | No; fix the request |
| 401 | `AuthenticationError` | No; fix the key |
| 404 | `NotFoundError` | No; fix the model or path |

## Notes

- Branch on `type` and `status_code`, not `code`; `code` is often `null` on validation errors. The SDK sets `exc.body` to the inner error object, not the whole envelope, so read `exc.body.get("type")`.
- Corrected from the official docs: the recipe says "the envelope is on `exc.body`", but `_make_status_error` in openai-python passes `body.get("error", body)` as the exception body (https://github.com/openai/openai-python/blob/81c165b9793f72bc6d5f1d55ba318b2adde8a27f/src/openai/_client.py, retrieved 2026-12-23).
- `complete_with_retry` and `CircuitBreaker` use names defined by the surrounding notebook (`client`, `time`, `random`, and the SDK exception imports).
- The list of error types is not complete in the source.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/09_error_handling.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Rate limit headers](./rate-limit-headers.md)
- [Streaming](../chat-completions/streaming.md)
