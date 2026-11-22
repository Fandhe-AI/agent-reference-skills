---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy
---

# Retry strategy

The source says the Google Gen AI SDK client libraries "include automatic retry logic with exponential backoff for handling transient errors". Corrected from the official docs: in google-genai 3.6.1 this needs `retry_options` (`HttpRetryOptions`); without it `retry_args` stops after one attempt, so HTTP errors such as `429` aren't retried. With it, the SDK retries network errors and, by default, HTTP `408`, `429`, `500`, `502`, `503` and `504`, a list that `http_status_codes` changes (Notes). This page explains when to retry per consumption option and how to configure retries through client parameters or `HttpRetryOptions`.

## Signature / Usage

### Client-level configuration (Python)

In google-genai 3.6.1 the client's `retry_options` apply to every request it sends (`_request` in `_api_client.py`), so use this client only for calls that are safe to retry, such as `generate_content`, and a client without `retry_options` for non-idempotent creates such as `client.batches.create()` (Idempotency in Notes; not in the official docs).

Adapted (not in the official docs): `"PROJECT_ID"` and `"LOCATION"` replace the source's undefined `PROJECT_ID` and `location="global"`; keep your client's location, and select `global` only if your data-residency requirements allow worldwide routing (Notes).

```python
from google import genai
from google.genai import types

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="LOCATION",
    http_options=types.HttpOptions(
        retry_options=types.HttpRetryOptions(
            initial_delay=1.0,
            attempts=5,
            http_status_codes=[408, 429, 500, 502, 503, 504],
        ),
        timeout=120 * 1000,
    ),
)
```

### Request-level configuration (Python)

Adapted (not in the official docs): `"PROJECT_ID"` and `"LOCATION"` replace the source's undefined `PROJECT_ID` and `location="global"`; keep your client's location, and select `global` only if your data-residency requirements allow worldwide routing (Notes).

```python
from google import genai
from google.genai import types

client = genai.Client(vertexai=True, project="PROJECT_ID", location="LOCATION")

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Tell me a joke about a rabbit.",
    config=types.GenerateContentConfig(
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                initial_delay=1.0,
                attempts=10,
                http_status_codes=[408, 429, 500, 502, 503, 504],
            ),
            timeout=120 * 1000,
        )
    )
)
```

### Flex PayGo (Python)

Adapted (not in the official docs): `project=PROJECT_ID` (undefined in the source) is written `project="PROJECT_ID"`; replace it with your project ID, and keep `global` only if data residency allows worldwide routing (Notes).

```python
from google import genai
from google.genai import types

client = genai.Client(
  vertexai=True, project="PROJECT_ID", location='global',
  http_options=types.HttpOptions(
    api_version="v1",
      headers={
        "X-Vertex-AI-LLM-Request-Type": "shared",
        "X-Vertex-AI-LLM-Shared-Request-Type": "flex" # Use Flex PayGo
      },
      timeout = 30 * 60 * 1000 # Increase to 30 minutes
  )
)
```

## Options / Props

### Retry parameters

| Name | Description | Default when `retry_options` is set |
|---|---|---|
| `initial_delay` | Initial delay in seconds before the first retry | `1.0` |
| `attempts` | Maximum number of attempts, including the original request (`5` means up to four retries; Notes) | `5` |
| `exp_base` | Base for the exponential backoff calculation | `2` |
| `max_delay` | Maximum delay in seconds between retries | `60` |
| `jitter` | Factor that adds a random delay to the backoff | `1` |
| `http_status_codes` | List of status codes that trigger a retry | `408, 429, 500, 502, 503, 504` (`_RETRY_HTTP_STATUS_CODES`, google-genai 3.6.1); with `retry_options` omitted, HTTP errors aren't retried (see the introduction) |

### Adjust for the payment model

| Model | Guidance |
|---|---|
| Standard PayGo | Shared resources; use exponential backoff for `429` caused by traffic spikes |
| Flex PayGo | Don't retry aggressively; increase the request timeout (for example to 30 minutes); the default timeout is 10 minutes because of slower processing and transparent retry |
| Priority PayGo | On `429`, retry with exponential backoff, but make sure you are not exceeding your quota |
| Provisioned Throughput | Reserved capacity; frequent errors usually mean you exceeded purchased capacity, so more retries may not help |

## Notes

- The source says the Python SDK automatically retries transient errors "up to four times" with an initial delay of about 1 second and a maximum delay of 60 seconds, while its parameter list gives `attempts` a default of `5` and calls it "the maximum number of retry attempts" (Corrected from the official docs: the table uses the SDK's definition instead). In google-genai 3.6.1 (`types.py`), `HttpRetryOptions.attempts` is the "Maximum number of attempts, including the original request" (default 5), so 5 attempts means up to four retries; when `http_status_codes` is not set, `_api_client.py` retries on 408, 429, 500, 502, 503, and 504 (so not on `501`). `HttpOptions.timeout` is in milliseconds.
- Retryable errors (source): HTTP `408` (Request Timeout), `429` (Too Many Requests), and `5xx` (Server Errors), plus network issues (socket timeouts and TCP disconnects). Permanent errors (for example `401` Authorization, `400` Bad Request) indicate issues with the request itself and shouldn't be retried without changes; do not retry client errors (`4xx` other than `429` / `408`). `499` (Client Closed Request) typically means the client closed the connection before the server could respond; check logs and increase the client-side timeout.
- Idempotency: always idempotent are list operations, get requests, token count requests, and embeddings requests; never idempotent are operations that create unique resources each time they succeed, such as creating a new tuned model. `generateContent` is not strictly idempotent because generative models are stochastic, but it is generally safe to retry for transient errors as it does not modify server-side state. Not in the official docs: that is about resource state; after a timeout or disconnect, a resent `generateContent` or embeddings request may be processed again, so inference and token usage can be duplicated and billed again.
- Endpoints: the `global` endpoint is recommended for availability; with regional endpoints, immediate retries may fail in an overloaded region, so consider failover. Select `global` only if your data-residency requirements allow worldwide routing, because `global` routes requests worldwide; otherwise use or fail over only to endpoints that meet them (not in the official docs for this page).
- Latency tolerance: for real-time (chat) workloads fail fast and limit attempts. For Batch Inference don't retry individual items; the Batch service retries requests within the job, and you only need to submit the job once.
- Best practices: exponential backoff (1s, 2s, 4s, 8s), jitter, retry only transient errors, set a maximum number of retries, log retries. Anti-patterns: retrying without backoff, retrying unretryable errors, unconditionally retrying non-idempotent operations, ignoring retry limits.
- The source also shows a Java example of client-level configuration and links a Colab notebook. Adapted from the official docs: the source's Python blocks pass `project=PROJECT_ID` without defining `PROJECT_ID` (a `NameError`); the examples use the string placeholder `"PROJECT_ID"`; the first two also replace `location="global"` with `"LOCATION"`.
- `vertexai=True` is documented in google-genai 3.6.1 (`client.py`) as the legacy flag for `enterprise`; both forms are accepted.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [error-code-429.md](./error-code-429.md)
- [standard-paygo.md](./standard-paygo.md)
- [priority-paygo.md](./priority-paygo.md)
- [consumption-options.md](./consumption-options.md)
