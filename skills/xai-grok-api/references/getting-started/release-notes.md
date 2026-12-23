---
source: https://docs.grok.com/developers/release-notes
---

# Release notes

Grok API release history from November 2024 through December 2026: models, APIs, retirements and features.

## Signature / Usage

The May entry "Grok Build" documents the Grok Build install one-liner. The official command pipes a download into `bash`, so it is split into download, inspect and run.

Adapted (not in the official docs): the official `curl -fsSL https://x.ai/cli/install.sh | bash` is split into download, inspect and run steps.

```bash
curl -fsSL -o install.sh https://x.ai/cli/install.sh
less install.sh
bash install.sh
```

Structured outputs schema from the December 2024 entry:

```json
{
    "name": "movie_response",
    "schema": {
        "type": "object",
        "properties": {
            "title": { "type": "string" },
            "rating": { "type": "number" }
        },
        "required": [ "title", "rating" ],
        "additionalProperties": false
    },
    "strict": true
}
```

## Notes

- The official Grok Build install command is `curl -fsSL https://x.ai/cli/install.sh | bash`; the Adapted fence above downloads and inspects the script before running it.
- Entries below are listed newest first, as in the source.

### December (2026)

- **Ramp limits**: Sudden sharp increases in usage on a model can return a `429` with code `slow_down`. See [Rate limits](./rate-limits.md).

### November (2026)

- **grok-build-0.1 end of life**: `grok-build-0.1` reached end of life on November 19, 2026 and is no longer served on the API.
- **grok-imagine-image-quality retired**: Requests to `grok-imagine-image-quality` and `grok-imagine-image-pro` are now served by `grok-imagine-image-2.0-low`: `grok-imagine-image-2.0` with `quality` set to `low`, at a lower per-image price. No request changes are needed. `usage.cost_in_usd_ticks` on each response reflects the lower price, and gRPC responses (xAI SDK) report `grok-imagine-image-2.0-low` as the `model`.

### October

- **Custom moderation controls**: You can now set content guidelines on text API requests. Add a `guidelines` array to a Chat Completions or Responses API request to set how Grok handles content in the `nsfw`, `violence`, and `profanity` categories. Grok follows the guidelines as it writes its response. See https://docs.grok.com/developers/advanced-api-usage/custom-moderation-controls.
- **Grok Voice 3.0 is available**: `grok-voice-3.0` is now available with Speech to Speech, at the same price as Grok Voice 2.0. `grok-voice-latest` now points to `grok-voice-3.0`, so sessions that use the alias are upgraded automatically. The API is unchanged.
- **Grok Voice 2.0 deprecation**: `grok-voice-2.0` is deprecated. To upgrade, set `model` to `grok-voice-3.0` or `grok-voice-latest`, at the same price.
- **grok-voice-transcribe-1.0 end of life**: `grok-voice-transcribe-1.0` is deprecated and reaches end of life on October 2, 2026. All requests to that slug are routed to `grok-voice-transcribe-2.0` at the same price, with higher accuracy.

### September

- **safety_identifier request field**: You can now send `safety_identifier`, an opaque end-user identifier assigned by your application, on Chat Completions, the Responses API, deferred chat completions, the Batch API, and the gRPC `GetCompletionsRequest`. It lets SpaceXSI attribute a policy violation to one of your end users rather than to your API key. The legacy `user` field is still accepted.
- **Grok 4.7**: Grok 4.7, SpaceXSI's frontier model for coding, agentic tasks, and knowledge work, is now available on the xAI API as `grok-4.7`. It has a 500k context window, text and image inputs with text-only output, and no text output limit. Pricing is $2 / $0.50 / $6 per 1M tokens (input / cached input / output) below 200k prompt tokens, and $4 / $1 / $12 above. Reasoning effort supports low, medium, high (default), and xhigh. On the Responses API, `grok-4.7` always returns `reasoning.encrypted_content`, even when `include` does not list it. It is also served on the US regional endpoint. Grok 4.7 Fast is the same model and costs 2x the standard token rates, or 1.5x for long-context requests. It's available only in Cursor and Grok Build, not on the public xAI API, and is billed through your plan there.
- **Grok Voice Transcribe 2.0**: `grok-voice-transcribe-2.0` is now available. Use `grok-voice-transcribe-1.0` or `grok-voice-transcribe-2.0`; the default is `grok-voice-transcribe-2.0`.
- **grok-imagine-image-quality retirement on November 2**: On November 2, 2026, `grok-imagine-image-quality` is retired. Requests to the slug will be served by `grok-imagine-image-2.0` with `quality` set to `low`, with no change to the request or response shape and at a lower per-image price. `grok-imagine-image` (1.0) is not affected.

### August

- **Image API updates**: **Auto quality.** The `quality` parameter on `grok-imagine-image-2.0` now accepts `auto`, and the default when `quality` is omitted has moved from `medium` to `auto`. Auto currently uses `low` for image generation and `medium` for image editing. Images are billed at the quality they are served at. Pass `low` or `medium` explicitly to pin a specific quality. **Five reference images.** Image editing now accepts up to 5 source images per request (was 3). **New aspect ratios.** Image generation and editing accept `21:9` (cinematic widescreen) and `5:2` (wide banners).
- **Grok 4.6**: Grok 4.6, SpaceXSI's frontier model for coding, agentic tasks, and knowledge work, is now available on the xAI API. It has a 500k context window, text and image inputs with text-only output, and no text output limit. Pricing is $2 / $0.50 / $6 per 1M tokens (input / cached input / output) below 200k prompt tokens, and $4 / $1 / $12 above. Reasoning effort supports low, medium, high (default), and xhigh.
- **Grok Bot**: Grok Bot is now available. Durable AI teammates that work on a persistent cloud computer, with messaging, approvals, connectors, and routines.

### July

- **grok-imagine-video-1.5 modalities**: `grok-imagine-video-1.5` now supports text-to-video, image-to-video, and reference-to-video (including optional preset voices), with native 1080p for T2V and I2V. Text-to-video on this model runs as text-to-image then image-to-video under the hood.
- **Grok Voice 2.0 is available**: `grok-voice-2.0` is now available with Speech to Speech. `grok-voice-latest` will route to this model starting August 5, 2026.
- **Adjustable VAD threshold for Speech to Text**: Speech to Text now accepts a `vad_threshold` parameter (streaming query param and batch multipart field) to tune the voice-activity gate that skips non-speech audio. Lower values transcribe quieter or noisier speech — useful for narrowband telephony — and `0` disables the gate.
- **Grok 4.5 available in the EU**: Grok 4.5 is now available in the API console for EU users.
- **Grok 4.5**: Grok 4.5, SpaceXSI's model for coding, agentic tasks, and knowledge work, is now available on the xAI API. Priced at $2 / 1M input tokens and $6 / 1M output tokens, with configurable reasoning effort (low, medium, or high; default high).

### June

- **Priority processing**: You can now request higher scheduling priority per request by setting `service_tier: "priority"` on text inference endpoints (Chat Completions and Responses). The response's `service_tier` field reports the tier actually applied, and priority rates are billed only when priority is used.
- **Public URLs and Files API ↔ image & video integration**: **Public URLs for Files** — turn any file in your Files API storage into a permanent, unauthenticated URL that anyone can open, embed, or share. Revocable at any time, or set an auto-expiry between 1 hour and 30 days. **Reference stored files as image & video inputs** — substitute `image_file_id`, `video_file_id`, or `reference_image_file_ids` for URL inputs across every image & video endpoint. **Persist image & video outputs to Files** — set `storage_options` on any image or video request to save the generated asset to your Files storage; pair with `storage_options.public_url` to publish a shareable link in one round trip.

### May

- **Smart turn for streaming STT**: The streaming Speech to Text API now supports Smart Turn end-of-turn detection. When enabled via the `smart_turn` query parameter, an ML model predicts whether the speaker has finished their thought at silence boundaries — reducing false endpointing during dictation, number sequences, and mid-sentence pauses. Use `smart_turn_timeout` to set a maximum silence fallback.
- **Context compaction**: The Context Compaction API is now available. You can shrink long conversations into a shorter context and reuse it in follow-up requests for lower cost, faster time-to-first-token, and sharper responses on long agent loops.
- **WebSocket Responses API mode**: Drive the Responses API over a single, long-lived WebSocket connection for lower end-to-end latency on tool-heavy agent workloads.
- **Image search in web search**: Web Search now supports explicitly searching for images. Enable `enable_image_search` to let Grok search directly for relevant images; responses can include returned images as Markdown image embeds.
- **Grok Build 0.1**: SpaceXSI's coding model, trained specifically for agentic coding workflows. Released in early access. The model slug was `grok-build-0.1`. It reached end of life on November 19, 2026.
- **Grok Build**: Grok Build is now available in beta. Use the interactive TUI, run headlessly in scripts, or build apps and orchestrators with the Agent Client Protocol. Install with a single command (see the Signature / Usage section).
- **Custom voices**: You can now clone a voice from a short audio clip and use it across the Text-to-Speech and Speech to Speech APIs. Create and manage your voice catalog from the SpaceXSI console.

### April

- **Cost tracking**: Every API response now includes the exact cost of the request via a `cost_in_usd_ticks` field in the `usage` object. Works across chat completions, Responses API, image generation, video generation, and streaming.
- **Files API TTL**: You can now set an expiration policy on uploaded files using `expires_after` or an explicit `expires_at` timestamp. Expired files are automatically deleted.
- **Grok Voice 1.0 is available**: Grok Voice 1.0 is now available with the Speech to Speech API.
- **Speech to Text is available**: The SpaceXSI Speech to Text API is now generally available. Transcribe audio to text in 25 languages with batch and streaming modes.

### March

- **Text-to-speech is available**: The Text-to-Speech API is now generally available.
- **Batch API supports image and video generation**: The Batch API now supports image generation, image editing, and video generation in addition to chat completions. Both server-side tools and client-side function tools are also now supported in batch requests. Image and video URLs in batch results expire after 1 hour.
- **Batch API JSONL file upload**: You can now create batches by uploading a JSONL file via the Files API. Supports all batch endpoints including chat, image, and video in a single file.
- **Grok 4.20 and Grok 4.20 multi-agent are live**.

### January

- **Video generation & next-gen image generation**: Video Generation and a revamped Image Generation are now available.
- **Batch API is released**: Batch API is available for all customers.

### December 2025

- **Grok Speech to Speech API is released**: Grok Speech to Speech API is generally available.

### November 2025

- **Grok 4.1 Fast is available in Enterprise API**.
- **Agent tools adapt to Grok 4.1 Fast models and tool prices dropped**: You can now use Grok 4.1 Fast models with the agent tools. The price of agent tools drops by up to 50% to no more than $5 per 1000 successful calls.
- **Files API is generally available**: You can now upload files and use them in chat conversations with the Files API.
- **New tools available**: **Collections Search Tool** — search through uploaded knowledge bases (collections) in chat conversations via the API. **Remote MCP Tools** — use tools from remote MCP servers in chat conversations via the API. **Mixing client-side and server-side tools** in the same chat conversation.

### October 2025

- **Tools are now generally available**: New agentic server-side tools including `web_search`, `x_search`, and `code_execution` are available.

### September 2025

- **Responses API is generally available**: You can now use our stateful Responses API to process requests.

### August 2025

- **Collections API is released**: You can upload files, create embeddings, and use them for inference with our Collections API.

### July 2025

- **Grok 4 is released**: You can now use Grok 4 via our API or on https://grok.com.

### June 2025

- **Management API is released**: You can manage your API keys via Management API at `https://management-api.x.ai`.

### May 2025

- **Cached prompt is now available**: You can now use cached prompt to save on repeated prompts.
- **Live search is available on API**: Users can generate completions with queries on supported data sources.

### April 2025

- **Grok 3 models launch on API**: Our latest flagship `Grok 3` models are now generally available via the API.

### March 2025

- **Image generation model available on API**.

### February 2025

- **Audit logs**: Team admins can now view audit logs on console.x.ai.

### January 2025

- **Docs dark mode**: Released dark mode support on docs.x.ai.
- **Status page**: Check service statuses across all SpaceXSI products at https://status.x.ai/.

### December 2024

- **Replit & SpaceXSI**: Replit Agents can now integrate with SpaceXSI.
- **Tokenizer playground**: Check out console.x.ai to get a better understanding of what counts as a token.
- **Structured outputs**: Grok can now format responses in a predefined, organized format rather than free-form text (schema example in the Signature / Usage section).
- **Released the new grok-2-1212 and grok-2-vision-1212 models**: offering better accuracy, instruction-following, and multilingual capabilities, following the public beta of the enterprise API with grok-beta and grok-vision-beta.

### November 2024

- **LangChain & SpaceXSI**: The API is now available through LangChain (https://python.langchain.com/integrations/providers/xai/, https://js.langchain.com/integrations/chat/xai/).
- **API public beta**: Immediate availability of the API, giving developers programmatic access to the Grok series of foundation models, via console.x.ai.

- Source: https://docs.grok.com/developers/release-notes (retrieved 2026-12-23)

## Related

- [Models](./models.md)
- [Pricing](./pricing.md)
- [Migration: May 15 retirement](./migration-may-15-retirement.md)
- [Migration: grok-imagine-image-quality retirement](./migration-imagine-image-quality-nov-2.md)
