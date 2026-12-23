---
source: https://aistudio.google.com/docs/pricing
---

# Gemini Developer API pricing

Pricing for the Gemini Developer API: Free, Paid, and Enterprise (Gemini Enterprise Agent Platform) plans, per-model token prices by inference tier (Standard / Batch / Flex / Priority / Contributor), tool and agent pricing.

## Signature / Usage

Adapted (not in the official docs): the official HTML table for Gemini 3.8 Flash (Standard) is shown as Markdown rows, with cell links reduced to their text.

```text
| Feature | Free Tier | Paid Tier, per 1M tokens in USD |
|---|---|---|
| Input price | Free of charge | $0.75 through December 31, 2026. $1.50 starting January 1, 2027. |
| Output price (including thinking tokens) | Free of charge | $3.75 through December 31, 2026. $7.50 starting January 1, 2027. |
| Context caching price | Free of charge | $0.075 through December 31, 2026. $0.15 starting January 1, 2027. $0.50 / 1,000,000 tokens per hour (storage price) through December 31, 2026. $1.00 / 1,000,000 tokens per hour (storage price) starting January 1, 2027. |
| Grounding with Google Search | Not available | 5,000 free search requests per month (shared across all Gemini 3 and newer models), then $14 per 1,000 requests (subject to a daily cap of 1,500 requests per day). |
| Grounding with Google Maps | Not available | 5,000 requests per month (free, shared across all Gemini 3 and newer models), then $14 / 1,000 search queries. |
| Used to improve our products | Yes | No |
```

## Options / Props

Plans:

| Plan | Description |
|------|-------------|
| Free | Limited access to certain models; free input and output tokens; Google AI Studio access; content used to improve products |
| Paid | Higher rate limits; context caching; Batch API (50% cost reduction); most advanced models; content not used to improve products |
| Enterprise | Powered by Gemini Enterprise Agent Platform; dedicated support, security and compliance, provisioned throughput, volume discounts |

Prices below are USD on the paid tier, per 1M tokens unless a unit is given.

Gemini 4 text models and Gemini Helium (context caching is implicit only; explicit caching is not supported):

| Model | Inference tier | Input | Output (including thinking tokens) | Context caching |
|---|---|---|---|---|
| `gemini-4-carbon` | Standard | $4.00 | $20.00 | $0.20 |
| `gemini-4-carbon` | Batch, Flex, Contributor | $2.00 | $10.00 | $0.10 |
| `gemini-4-carbon` | Priority | $7.20 | $36.00 | $0.36 |
| `gemini-4-neon` | Standard | $3.00 | $15.00 | $0.15 |
| `gemini-4-neon` | Batch, Flex, Contributor | $1.50 | $7.50 | $0.075 |
| `gemini-4-neon` | Priority | $5.40 | $27.00 | $0.27 |
| `gemini-helium` | Standard | $1.50 | $7.50 | $0.075 |
| `gemini-helium` | Batch, Flex | $0.75 | $3.75 | $0.0375 |
| `gemini-helium` | Priority | $2.70 | $13.50 | $0.135 |
| `gemini-4-hydrogen` | Standard | $1.50 | $7.50 | $0.075 |
| `gemini-4-hydrogen` | Batch, Flex | $0.75 | $3.75 | $0.0375 |
| `gemini-4-hydrogen` | Priority | $2.70 | $13.50 | $0.135 |

Carbon and Neon are not available on the Free tier. Helium and Hydrogen are free of charge on the Free tier for Standard and Priority; Batch and Flex are not available there. Only Carbon and Neon have a Contributor table.

Other models:

| Model | Input | Output | Notes |
|---|---|---|---|
| `gemini-live-1` | $0.75 (text); $3.00 or $0.005/min (audio); $1.00 or ~$0.015/min (image / video at 1 FPS) | $4.50 (text); $12.00 or $0.018/min (audio) | Free tier: free of charge. Implicit caching only: $0.0375 (text), $0.15 (audio), $0.05 (image / video) |
| `gemini-live-duplex-1` | Session time: $0.09/min (audio), $0.105/min (audio + video at 1 FPS), $0.02/min (standby) | Thinking tokens: $1.50 input / $7.50 output / $0.075 cached input per 1M | Free tier: free of charge except standby (not available). Billed per second while connected, including silence; a WebRTC session that ends with no conversation has a 15-second minimum |
| `gemini-4-live` | $0.75 (text); $3.00 or $0.005/min (audio); $1.00 or $0.002/min (image / video) | $4.50 (text); $12.00 or $0.018/min (audio) | Free tier: free of charge |
| `gemini-4-live-translate` | $3.50 or $0.0053/min (audio) | $21.00 or $0.0315/min (audio) | Free tier: free of charge. About $0.0368/min in total, at 25 tokens per second of audio |
| `gemini-transcribe-1` | $1.25 or $0.0019/min (audio) | $7.50 or $0.0013/min (text) | Free tier: free of charge. About $0.0032/min ($0.19/hour) blended |
| `gemini-transcribe-live-1` | $2.50 or $0.0038/min (audio) | $15.00 or $0.0026/min (text) | Free tier: free of charge. About $0.0064/min ($0.38/hour) blended |
| `gemini-3.8-flash` (Standard) | $0.75 through December 31, 2026; $1.50 starting January 1, 2027 | $3.75 through December 31, 2026; $7.50 starting January 1, 2027 | Full Standard table above; Batch, Flex and Priority tables are on the page |
| `genie-4` | $1.50 (text / reference image) | $9.00 (text); $17.50 (video, audio included) | No Free tier, Batch, Flex or Priority. Video is 240 tokens per frame (5,760 tokens per second at 24 fps), about $0.10 per second (~$6.05 per minute). Always call `complete()` to end a session and stop billing |
| `gemini-omni-1.2-flash` | $1.50 (text / image / video) | $9.00 (text); $12.00 (video) | Not available on the Free tier. 5,792 tokens per second of 720p video (about $0.07/s); 360p 1,931 tokens/s ($0.023/s); 1080p with upsampling 8,688 tokens/s ($0.104/s); 4K with upsampling 17,376 tokens/s ($0.209/s) |
| `gemini-nano-banana-3` (Standard) | $1.50 (text / image / video) | $7.50 (text and thinking); $30.00 (images: $0.0336 per 1K, $0.0504 per 2K, $0.113 per 4K, $0.3402 per 8K image) | Not available on the Free tier |
| `gemini-nano-banana-3` (Batch) | $0.75 (text / image / video) | $3.75 (text and thinking); $15.00 (images: $0.0168 per 1K, $0.0252 per 2K, $0.0567 per 4K, $0.1701 per 8K image) | Not available on the Free tier |
| `lyria-4` | $0.10 per song | n/a | Not available on the Free tier. Billed per request, including each editing turn; blocked requests aren't billed |
| `lyria-3.5` | $0.08 per song | n/a | Not available on the Free tier |
| `lyria-3-clip-preview`, `lyria-3-pro-preview` | $0.04 per song (Clip, 30s); $0.08 per song (Pro, full song) | n/a | Not available on the Free tier |
| `gemini-decision-2`, `gemini-decision-1` | $0.10 (text, image, video, audio, PDF) | Not applicable (0 output tokens) | Free tier: free of charge. Context caching not available; Batch API isn't supported. Shared input tokens are billed once per request; each question adds its own instruction, criteria and formatting tokens |
| `gemini-embedding-2` (Standard) | Text $0.20; image $0.45 ($0.00012 per image); audio $6.50 ($0.00016 per second); video $12.00 ($0.00079 per frame) | n/a | Free tier: free of charge. Batch is half: text $0.10, image $0.225, audio $3.25, video $6.00 |
| `gemini-robotics-er-2-preview` (Standard) | $1.00 (text / image / video / audio) through December 31, 2026; $2.00 starting January 1, 2027 | $5.00 through December 31, 2026; $10.00 starting January 1, 2027 | Free tier: free of charge. Batch is half |
| `gemini-robotics-er-2-streaming-preview` | $1.00 (text / image / video / audio) through December 31, 2026; $2.00 starting January 1, 2027 | $5.00 through December 31, 2026; $10.00 starting January 1, 2027 | Free tier: free of charge |

Sections on the official page whose prices are not transcribed here: Gemini 3.6 Flash, Gemini 3.5 Transcribe, Gemini 3.5 Transcribe Live, Gemini 3.5 Flash-Lite, Gemini 3.8 Live / Live Extended Thinking / 3.1 Flash Live Preview, Gemini 3.5 Live Translate, Gemini 3.1 Flash-Lite, Gemini 3.1 Pro Preview, Gemini Nano Banana 2.1, Gemini 3.1 Flash Image, Gemini 3.1 Flash Lite Image, Gemini 3.8 Flash TTS, Gemini 3.8 Flash-Lite TTS, Gemini 3.1 Flash TTS Preview, Gemini 3 Flash Preview, Gemini 3 Pro Image, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash Native Audio (Live API), Gemini 2.5 Flash Image, Gemini 2.5 Flash / Pro Preview TTS, Gemini Embedding, and Gemma 4. There is no section for Veo, `gemini-4-argon`, or `gemini-omni-1.1-flash`.

Tool pricing:

| Tool | Free tier | Paid tier |
|------|------|---------|
| Google Search | 500 RPD free (limit shared for Flash and Flash-Lite); not available for Pro | Gemini 2.5 models: 1,500 RPD free (shared for Flash and Flash-Lite), then $35 / 1,000 grounded prompts. Gemini 3 and newer: 5,000 free search requests per month (shared), then $14 per 1,000 requests, subject to a default daily cap of 1,500 requests per day (RPD) per project |
| Google Maps | 500 RPD; not available for Pro | Gemini 2.5 models: 1,500 RPD free (shared for Flash and Flash-Lite), 10,000 RPD free for Pro, then $25 / 1,000 grounded prompts. Gemini 3 and newer: 5,000 requests per month (free, shared), then $14 / 1,000 search queries |
| Code execution | Free of charge | Standard token rates for the selected model; no charge for session runtime. Generated code and results are billed as Output tokens when created and Input tokens when reused |
| URL context | Free of charge | Charged as input tokens per model pricing |
| Computer use | Not available | Charged as regular tokens per model pricing (for example, standard Gemini 3.8 Flash pricing) |
| File search | Free of charge | Embeddings at Gemini Embedding ($0.15 / 1M tokens) or Gemini Embedding 2 rates; retrieved document tokens charged as regular tokens |
| Tool retrieval | Free of charge | No separate charge. The deferred tool list, tool search instructions and loaded tool schemas are charged as input tokens; each server-side tool search runs an extra model call charged at the input token rate |
| Custom Tools endpoint (Gemini 3.1 Pro Preview) | Not available | Same as Gemini 3.1 Pro Preview pricing |

Agent pricing: the Deep Research agent, Managed agents and Antigravity Agent are charged at standard Gemini list rates for all model inference (input, output, intermediate reasoning tokens).

| Agent | Tools |
|---|---|
| Gemini Deep Research agent | Tool usage fees apply per the existing pricing structure: Search Grounding excludes retrieved tokens; URL context and File Search include them |
| Managed agents in Gemini API, Antigravity Agent | Environment compute (CPU, memory, sandbox execution) is not billed during the preview period |

## Notes

- Source: https://aistudio.google.com/docs/pricing (fetched 2026-12-23; every price on this page, the tools and agents tables, and the Notes were compared with the official page). Prices change and several models list a price step on a stated date, so read the model section on the live page before quoting a price.
- Adapted from the official page: the HTML tables are written as Markdown, and identical inference-tier rows are merged.
- Grounding with Google Search: one request can trigger several search queries, and each query is charged individually on Gemini 3 and newer models.
- `gemini-4-argon` has no pricing section: requests from existing projects route to `gemini-4-carbon` at Carbon rates. `gemini-omni-1.1-flash` requests route to `gemini-omni-1.2-flash`.
- Every token the model processes is billed on Gemini 4 models and Helium, including thinking tokens and internal tool system instructions and function declarations when using grounding.
- The Contributor tier is invite-only and gives 50% off Standard token rates; Google may use prompts and responses on participating models to improve its products. Speed and reliability match Standard.
- Upcoming: from January 12, 2027 cache writes on all Gemini 4 models cost 1.25x the service tier's base input rate, with a default minimum 5-minute TTL for the 95% read discount; you can opt out of cache writes ahead of time (see `../interactions-core/implicit-caching.md`).
- Document token billing: `DOCUMENT` modality tokens (for example PDFs) are billed at the image token rate and appear under the `DOCUMENT` modality in `promptTokensDetails` per this page; the document processing guide says Gemini 3 reports PDF page tokens under the image modality instead.
- Agentic video understanding token usage is variable; it typically results in up to 88% fewer input tokens for long-form video, depending on query complexity and dynamic sampling depth (which may exceed 1 FPS for detailed visual segments).
- With dynamic retrieval, only requests containing at least one grounding support URL from the web are charged for Grounding with Google Search.
- The Google Search daily cap applies per project across all paid tiers and resets at midnight Pacific Time; for higher daily limits the page points to Vertex AI (default quota of 1,000,000 search queries per day).
- Google AI Studio usage is free in all available regions. Gemini Enterprise Agent Platform prices may differ from those listed.

## Related

- [billing](./billing.md)
- [rate-limits](./rate-limits.md)
- [flex-inference](./flex-inference.md)
- [priority-inference](./priority-inference.md)
- [batch-api](./batch-api.md)
