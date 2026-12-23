---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview
---

# Context caching overview

Context caching reduces the cost and latency of Gemini requests that contain repeated content. Agent Platform offers two types: implicit caching (automatic, on by default, with in-memory and durable tiers) and explicit caching (you create a cache through the API and reference it by resource name). In both cases the `cachedContentTokenCount` field in the response metadata reports how many input tokens came from the cache.

## Signature / Usage

### Create an explicit cache (REST)

Host and path (not in the official docs): `LOCATION` appears both as the host's region prefix (`LOCATION-aiplatform.googleapis.com`) and in the path (`locations/LOCATION`). For `global`, drop the host prefix and keep `locations/global` in the path; the locations page says "When using the global endpoint, use `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent` instead of a service endpoint prepended with `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com`." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations). This applies to the `cachedContents` URL on this page.

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create (request body that you `POST` to `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents`):

```json
{
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID",
  "displayName": "CACHE_DISPLAY_NAME",
  "contents": [{
    "role": "user",
      "parts": [{
        "fileData": {
          "mimeType": "MIME_TYPE",
          "fileUri": "CONTENT_TO_CACHE_URI"
        }
      }]
  },
  {
    "role": "model",
      "parts": [{
        "text": "This is sample text to demonstrate explicit caching."
      }]
  }]
}
```

A request then references the cache by its resource name (`cached_content` in the Gen AI SDK); see context-cache-use.md.

### Increase the chance of an implicit cache hit

- Place large and common contents at the beginning of your prompt.
- Send requests with a similar prefix in a short amount of time.

## Options / Props

### Limits

| Context caching limits ||
|---|---|
| Minimum cache token count for implicit and explicit caching | - **Gemini 3 models (with exceptions):** 4,096 tokens - **Gemini 4 Argon and later models (implicit caching only):** 4,096 tokens - **Gemini 3.0 Flash Preview, 3.1 Pro Preview, 3.7 Flash, and 3.8 Flash:** 6,144 tokens (explicit caching is supported too; see Notes) - **Gemini 2 family models:** 2,048 tokens |
| Maximum size of content you can cache using a blob or text | 10 MB |
| Minimum time before a cache expires after it's created | 1 minute |
| Maximum time before a cache expires after it's created | There isn't a maximum cache duration |
| Maximum lifetime of an implicitly cached prefix | Up to 24 hours |

## Notes

- Implicit caching: enabled by default for all Google Cloud projects; a discount on cached tokens compared to standard input tokens (95% on Gemini 4 Argon and later models, 90% on Gemini 3 and Gemini 2.5 models, 75% on Gemini 2 and earlier models); no separate storage costs; a cached prefix expires no later than 24 hours after creation, and most entries are evicted earlier.
- Explicit caching: you create, use, update and delete caches with the API; the discount on cached tokens is 90% on Gemini 3 and Gemini 2.5 models and 75% on Gemini 2 and earlier models; Gemini 4 models and Gemini Helium don't support explicit caching ([get-started-with-gemini-4.md](../overview-setup-sdk/get-started-with-gemini-4.md)); storage costs depend on how long caches are stored; caches expire 60 minutes after creation by default, and the TTL can be updated.
- Models with in-memory implicit caching (list retrieved 2026-12-24): Gemini Robotics ER 2 (preview), Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini Nano Banana 3, Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image (Nano Banana 2), Gemini 3 Pro Image (Nano Banana Pro), Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash.
- Models with durable implicit caching (list retrieved 2026-12-24): Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash.
- Models with explicit caching (list retrieved 2026-12-24): Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash.
- Billing: unless cache write pricing applies, you pay for the input tokens used to create an implicit or explicit cache at the standard input token price. Pricing: https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#context-caching
- Starting on January 12, 2027, Gemini 4 Hydrogen and later models support cache control features with TTL configuration; for these models, cache writes are billed at 1.25x the standard input token price by default, and longer retention costs more.
- Implicit caching stores prefixes in two tiers: in-memory (evicted as memory capacity is reclaimed) and durable (an evicted prefix moves to durable storage; only on the durable implicit caching models above). Both tiers are on by default; you can disable durable caching and keep in-memory caching, or disable implicit caching entirely. See the Zero data retention page for data retention concerns.
- Implicit caching also supports open models (Agent Platform open models for MaaS).
- Explicit caches interact with implicit caching and can lead to additional caching beyond the specified contents. To prevent cache data retention, disable implicit caching and avoid creating explicit caches.
- Implicit and explicit caching are supported with Provisioned Throughput (GA since December 11, 2026). Caches work across traffic types: a cache created while using Provisioned Throughput also works with PayGo.
- Availability: regions where Generative AI on Agent Platform is available.
- When caching objects stored in a Cloud Storage bucket, don't change the objects until the cached contents are expired or deleted; updates can make the cached contents unusable.
- Isolation: Google Cloud uses your project number to isolate cached data, and cached content is never shared across projects. In agentic workloads, scope cached prompt data and outputs to each user session and align cache boundaries with end-user permissions so an agent can't reuse cached credentials or data across users.
- VPC Service Controls is supported; if you use Cloud Storage to build your cache, include the bucket in your service perimeter.
- The source page has no code block; the snippet is borrowed from the create page.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- The source says "Gemini Enterprise API" for the Agent Platform API (formerly the Vertex AI API).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview (retrieved 2026-11-21; limits and supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the limits table labels Gemini 3.0 Flash Preview, 3.1 Pro Preview, 3.7 Flash and 3.8 Flash "(implicit caching only)", but the same page's list of models with explicit caching has all four, and each model's own page lists "explicit context caching" as supported (https://docs.cloud.google.com/gemini/platform/models/gemini/3-8-flash, https://docs.cloud.google.com/gemini/platform/models/gemini/3-7-flash, https://docs.cloud.google.com/gemini/platform/models/gemini/3-1-pro, https://docs.cloud.google.com/gemini/platform/models/gemini/3-flash, retrieved 2026-12-24). The list and the model pages are followed here, so the limits table above says explicit caching is supported instead of repeating the label.

## Related

- [context-cache-create.md](./context-cache-create.md)
- [context-cache-use.md](./context-cache-use.md)
- [batch-inference.md](./batch-inference.md)
