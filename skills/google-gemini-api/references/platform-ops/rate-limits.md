---
source: https://aistudio.google.com/docs/rate-limits
---

# Rate limits

Rate limits regulate the number of requests to the Gemini API within a timeframe. Active limits are shown in Google AI Studio (`https://aistudio.google.com/rate-limit`).

## Signature / Usage

Source page has no code; spend-based limits and usage tiers from the page:

```text
| Usage tier | Spend rate limit (per 10 minutes) |
| :--- | :--- |
| **Free** | N/A |
| **Tier 1** | $10 |
| **Tier 2** | $200 |
| **Tier 3** | $200 |
```

## Options / Props

Dimensions: requests per minute (RPM), tokens per minute input (TPM), requests per day (RPD). Exceeding any one triggers a rate limit error. Image models also have images per minute (IPM); some models have a tokens per day (TPD) limit.

Usage tiers:

| Usage tier | Prepay qualification | Postpay qualification | Billing tier cap |
|---|---|---|---|
| Free | Active project or free trial; some projects need verification | Same as Prepay | N/A |
| Tier 1 | Set up billing and make the minimum Prepay purchase (usually $5) | Set up and link an active billing account | $250 |
| Tier 2 | Add $100 total to your Prepay balance (no waiting period) | Paid $100 + 3 days from first successful payment | $2,000 |
| Tier 3 | Add $1,000 total to your Prepay balance (no waiting period) | Paid $1,000 + 30 days from first successful payment | $20,000 - $100,000+ |

Standard interactive limits by model (RPM / TPM / RPD):

| Model | Free | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|
| `gemini-transcribe-1` | 30 / 100,000 / 300 | 150 / 1,000,000 / 1,500 | 1,000 / 2,000,000 / Unlimited | 4,000 / 5,000,000 / Unlimited |
| `gemini-transcribe-live-1` | Not set / 50,000 / Not set | Not set / 200,000 / Not set | Not set / 1,000,000 / Not set | Not set / 2,000,000 / Not set |
| `gemini-nano-banana-3` | Not supported | 100 / 500,000 / 1,000 | 1,000 / 1,000,000 / 15,000 | 5,000 / 10,000,000 / Unlimited |
| `lyria-4` | Not supported | 150 / 4,000,000 / 500 | 500 / 10,000,000 / Unlimited | 5,000 / 30,000,000 / Unlimited |
| `gemini-live-1` | 5 / 65,000 / 20 | 150 / 250,000 / 5,000 | 300 / 600,000 / 15,000 | 1,000 / 5,000,000 / 50,000 |
| `gemini-live-duplex-1` | 5 / 65,000 / 5 | 10 / 200,000 / 500 | 25 / 1,000,000 / Unlimited | 50 / 2,000,000 / Unlimited |
| `gemini-4-live` | Not set / 65,000 / Not set | Not set / 250,000 / Not set | Not set / 600,000 / Not set | Not set / 15,000,000 / Not set |
| `gemini-4-live-translate` | Not set / 20,000 / Not set | Not set / 100,000 / Not set | Not set / 1,000,000 / Not set | Not set / 5,000,000 / Not set |
| `gemini-decision-2` | 200 / 50,000 / 10,000 | 4,500 / 3,000,000 / 150,000 | 15,000 / 12,000,000 / Unlimited | 90,000 / 60,000,000 / Unlimited |
| `gemini-decision-1` | 200 / 50,000 / 10,000 | 4,500 / 3,000,000 / 150,000 | 15,000 / 12,000,000 / Unlimited | 90,000 / 60,000,000 / Unlimited |

Models without a TPM limit on the page:

| Model | Limit | Free | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|---|---|
| `gemini-omni-1.2-flash` | RPM / RPD | Not supported | 8 / 40 | 16 / 200 | 40 / 2,000 |
| `genie-4` | Concurrent active sessions / RPD | Not supported | 2 / 50 | 5 / 250 | 10 / 1,000 |

Concurrent-session caps (Free / Tier 1 / Tier 2 / Tier 3): `gemini-live-1` 5 / 100 / 250 / 1,000; `gemini-live-duplex-1` 1 / 10 / 25 / 50.

Batch API limits (separate from non-batch calls):

| Limit | Value |
|---|---|
| Concurrent batch requests | 100 |
| Input file size limit | 2GB |
| File storage limit | 20GB |

Batch enqueued tokens per model (names as on the page):

| Model | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Gemini Carbon | 5,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini Neon | 5,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini Helium | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini Hydrogen | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 3.1 Pro Preview | 5,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 3.8 Flash | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 3.6 Flash | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 3.5 Flash-Lite | 10,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 3.1 Flash Lite | 10,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 3.1 Flash Lite Preview | 10,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 2.5 Pro TTS | 25,000 | 100,000 | 1,000,000 |
| Gemini 2.5 Flash Image Preview | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 2.5 Flash TTS | 100,000 | 100,000 | 4,000,000 |
| Gemini 2.5 Flash Lite | 10,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 2.5 Flash Lite Preview | 10,000,000 | 500,000,000 | 1,000,000,000 |
| Gemini 2.0 Flash | 10,000,000 | 1,000,000,000 | 5,000,000,000 |
| Gemini 2.0 Flash Image | 3,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 2.0 Flash Lite | 10,000,000 | 1,000,000,000 | 5,000,000,000 |
| Gemini Nano Banana 3 | 2,000,000 | 400,000,000 | 1,000,000,000 |
| Gemini 3.1 Flash Image Preview | 1,000,000 | 250,000,000 | 750,000,000 |
| Gemini 3.1 Flash Lite Image | 2,000,000 | 270,000,000 | 1,000,000,000 |
| Gemini 3 Pro Image Preview | 2,000,000 | 270,000,000 | 1,000,000,000 |
| Gemini Embedding | 500,000 | 5,000,000 | 10,000,000 |

## Notes

- Source: https://aistudio.google.com/docs/rate-limits (fetched 2026-12-23; every table compared with the official page). For models not listed here, the page points to the AI Studio rate limit page.
- Adapted from the official page: the per-model tables are merged into one table per limit type.
- Limits apply per project, not per API key. RPD quotas reset at midnight Pacific time.
- Limits vary by model; experimental and preview models are more restricted. Specified limits are not guaranteed.
- Built-in tools have their own limits; for example Grounding with Google Search on Gemini 3 and newer models has a default limit of 1,500 requests per day (RPD) per project on the Gemini Developer API.
- Spend-based limits use a rolling 10-minute window; exceeding returns `429 RESOURCE_EXHAUSTED`. Resolve by waiting and retrying, reducing expensive requests, or requesting an increase. Cache-hit input tokens count at the discounted cached rate toward the spend limit, but 1:1 toward TPM.
- `RESOURCE_EXHAUSTED` is the status name used by this page; the Interactions API reports 429 with snake_case codes such as `rate_limit_exceeded` or `quota_exceeded` (see api-errors.md).
- `gemini-live-duplex-1` (`v1beta`): exceeding a concurrent-session or token limit returns `RESOURCE_EXHAUSTED` as HTTP `429` on REST and WebRTC handshakes, WebSocket close code `1011`, or a JSON `error` event with code `rate_limit_exceeded`, `quota_exceeded`, or `too_many_requests`.
- `gemini-transcribe-1`, `lyria-4`, `genie-4`, `gemini-decision-2` and `gemini-decision-1` don't support the Batch API, Flex, or Priority inference. Genie 4 in-session control messages do not consume separate RPM or RPD quota.
- Tier upgrades are automatic. Prepay counts total credits added to the balance (manual purchases and auto-reloads, minus chargebacks or reversals) as soon as the payment clears. Postpay counts cumulative payments on Google Cloud services plus the time since the first successful payment. Free to Tier 1 typically takes effect instantly; later upgrades usually reflect within 10 minutes.
- Priority inference has its own limits: default 0.3x the standard rate limit for each model and tier, and its consumption also counts toward the overall interactive limits.
- Rate limit increase requests (custom limits beyond Tier 3 or an unlimited billing tier cap) go through a form; no guarantee is offered.

## Related

- [billing](./billing.md)
- [batch-api](./batch-api.md)
- [priority-inference](./priority-inference.md)
- [api-errors](./api-errors.md)
