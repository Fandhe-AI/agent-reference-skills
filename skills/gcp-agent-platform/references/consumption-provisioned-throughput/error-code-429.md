---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429
---

# Error code 429

Error `429` is returned when the number of requests exceeds the capacity allocated to process them. The message depends on the quota framework (pay-as-you-go or Provisioned Throughput), and so does the fix.

## Signature / Usage

Snippet taken from the retry-strategy page (see Notes): the SDK retry configuration used to handle `429`. It sends no request-type header, so a matching Provisioned Throughput order is used first (table below). Use this retrying client only for calls safe to resend, and another client for creates such as `client.batches.create()` ([retry-strategy.md](./retry-strategy.md)).

Adapted (not in the official docs): `project=PROJECT_ID` (undefined in the source) is written `project="PROJECT_ID"`; replace it with your project ID (Notes). `location="global"` is written `location="LOCATION"`: use your client's existing location, or one that fits your data-residency requirements and Provisioned Throughput order (`global` only if they allow it).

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

## Options / Props

### Messages by quota framework

| Quota framework | Message |
|---|---|
| Pay-as-you-go | `Resource exhausted, please try again later.` |
| Provisioned Throughput | `Too many requests. Exceeded the Provisioned Throughput.` |

### Fixes

| Framework | Option |
|---|---|
| Pay-as-you-go | Use the global endpoint instead of a regional endpoint whenever possible. Select `global` only if your data-residency requirements allow worldwide routing, because `global` routes requests worldwide; otherwise use or fail over only to endpoints that meet them (see [standard-paygo.md](./standard-paygo.md); not in the official docs for this page). |
| Pay-as-you-go | Implement a retry strategy with truncated exponential backoff |
| Pay-as-you-go | If your model uses quotas, submit a Quota Increase Request (QIR); if it uses Standard PayGo, smoothing traffic and reducing large spikes can help |
| Pay-as-you-go | Acceleration limits can cause `429` after a sharp usage increase: ramp up gradually and keep consistent usage patterns |
| Pay-as-you-go | Subscribe to Provisioned Throughput for a more consistent level of service |
| Pay-as-you-go | Turn on inference request metadata logs and run the error rate query to see which seconds and models received `429` |
| Provisioned Throughput | Use the default behavior (no header in prediction requests); overages are processed on-demand and billed as pay-as-you-go |
| Provisioned Throughput | Increase the number of GSUs in your subscription |
| Provisioned Throughput | Turn on inference request metadata logs, run the error rate query, and the spillover by minute query to see which requests spilled over |

## Notes

- Without a Provisioned Throughput subscription, `429` means resources aren't available to your application; you can retry, but the request isn't counted against your error rate in the SLA.
- For projects with Provisioned Throughput, the purchased amount of throughput is reserved for the project's actual usage. For standard Provisioned Throughput, when you use less than your purchased amount, errors that might otherwise be `429` are returned as `5XX` and count toward the SLA error rate. For Single Zone Provisioned Throughput, in that case capacity-related `429` errors are treated as `5XX` but don't count toward the SLA error rate. When you exceed the purchased amount, the additional requests are processed on-demand as pay-as-you-go by default; with `X-Vertex-AI-LLM-Request-Type: dedicated`, they return `429` instead and the caller must handle it.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/retry-strategy
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429 (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's Python example passes `project=PROJECT_ID` without defining `PROJECT_ID` (a `NameError`); the example uses the string placeholder `"PROJECT_ID"`. Its `location="global"` is written `"LOCATION"`, so a regional client keeps its processing location and its regional Provisioned Throughput order.

## Related

- [retry-strategy.md](./retry-strategy.md)
- [standard-paygo.md](./standard-paygo.md)
- [use-provisioned-throughput.md](./use-provisioned-throughput.md)
- [provisioned-throughput.md](./provisioned-throughput.md)
