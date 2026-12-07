# advanced

| Name | Description | Path |
| --- | --- | --- |
| Asynchronous requests | Concurrent requests with `AsyncClient` or `AsyncOpenAI` and a semaphore to cap parallelism. | [async-requests.md](./async-requests.md) |
| Batch API | Create a batch, add requests, poll, and fetch results at reduced pricing without per-minute rate limits. | [batch-api.md](./batch-api.md) |
| Batch operations (cancel, list, request status, cost) | Cancel and list batches, per-request metadata, and cost tracking. | [batch-operations.md](./batch-operations.md) |
| Batch JSONL file upload and limits | Create a batch from an uploaded JSONL file, plus batch limitations. | [batch-jsonl-upload.md](./batch-jsonl-upload.md) |
| Context compaction | Compress a long conversation into a compaction item passed back verbatim, lowering input cost and latency. | [context-compaction.md](./context-compaction.md) |
| Custom moderation controls | Use a `guidelines` array in a request to set how specific content categories are handled. | [custom-moderation-controls.md](./custom-moderation-controls.md) |
| Deferred chat completions | Create a chat completion, get a `request_id`, and retrieve the result later within 24 hours. | [deferred-chat-completions.md](./deferred-chat-completions.md) |
| mTLS authentication | Mutual TLS so only machines with a valid client certificate can call the API via `mtls.api.x.ai`. | [mtls.md](./mtls.md) |
| Priority processing | `service_tier: "priority"` for higher scheduling priority at a premium token price. | [priority-processing.md](./priority-processing.md) |
| Prompt caching (overview) | Automatic caching of matching leading messages for faster time-to-first-token and lower cost. | [prompt-caching.md](./prompt-caching.md) |
| Prompt caching: how it works | The cache serves the leading messages that exactly match a previous request as a prefix. | [prompt-caching-how-it-works.md](./prompt-caching-how-it-works.md) |
| Maximizing cache hits (`prompt_cache_key`, `x-grok-conv-id`) | Route one conversation's requests to the same server with `prompt_cache_key` or the `x-grok-conv-id` header. | [prompt-caching-maximizing-cache-hits.md](./prompt-caching-maximizing-cache-hits.md) |
| What breaks prompt caching | Changing an earlier message breaks the cache from that point; append new messages to keep it warm. | [prompt-caching-what-breaks.md](./prompt-caching-what-breaks.md) |
| Prompt caching usage and pricing | Read cached token counts from the `usage` object; cached tokens are billed at a reduced price. | [prompt-caching-usage-and-pricing.md](./prompt-caching-usage-and-pricing.md) |
| Prompt caching best practices and FAQ | Checklist for maximizing cache hits, supported models, and common questions. | [prompt-caching-best-practices.md](./prompt-caching-best-practices.md) |
| Regional endpoints | `us.api.x.ai/v1` for US-based request handling; the global endpoint does not guarantee processing location. | [regions.md](./regions.md) |
| Troubleshooting reasoning | Common mistakes that lose reasoning across multi-turn requests (the call returns `200` but results degrade) and how to fix them. | [troubleshooting-reasoning.md](./troubleshooting-reasoning.md) |
| Troubleshooting tool call IDs | Mismatched `call_id` values in function call results and how to fix them. | [troubleshooting-tool-call-ids.md](./troubleshooting-tool-call-ids.md) |
| Output watermarking | Invisible watermarks in generated text (opt-in) and audio (on by default), detectable via the `x-watermark` header. | [watermarking.md](./watermarking.md) |
| WebSocket mode | Drive the Responses API over one long-lived WebSocket to `/v1/responses`, sending only new input items on follow-up turns. | [websocket-mode.md](./websocket-mode.md) |
