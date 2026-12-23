---
source: https://ai-sdk.dev/providers/ai-sdk-providers/google
---

# Google

Use Google Gemini models through AI Gateway (recommended, plain model strings) or directly through the `@ai-sdk/google` provider (Generative AI API, Interactions API, Live realtime, embeddings, image, speech, decision models).

## Signature / Usage

```bash
npm i ai @ai-sdk/google
export GOOGLE_GENERATIVE_AI_API_KEY=your_api_key_here
```

```ts
import { google } from '@ai-sdk/google';
import { generateText } from 'ai';

const { text } = await generateText({
  model: google('gemini-4-argon'),
  prompt: 'Write a vegetarian lasagna recipe for 4 people.',
});
```

Customized instance: `import { createGoogle } from '@ai-sdk/google'; const google = createGoogle({ /* custom settings */ });`. Factories: `google(id)`, `google.interactions(id | { agent } | { managedAgent })`, `google.embedding(id)`, `google.image(id)`, `google.speech(id)`, `google.translation(id)`, `google.experimental_realtime(id)`, `google.decisionModel(id)`, `google.extractionModel(id)`, `google.tools.*`.

Via AI Gateway, pass a model string such as `'google/gemini-4-argon'`; Google model options go through `providerOptions.google`, and support depends on the model and serving provider. AI Gateway does not expose every API of `@ai-sdk/google` (for example `google.interactions(...)`).

## Options / Props

`createGoogle` settings (all optional):

| Name | Type | Description |
| --- | --- | --- |
| batchResultDownloads | object | Settings for file-based JSON Lines batch results (`maxLineBytes`, default 64 MiB). |
| baseURL | string | URL prefix. Default `https://generativelanguage.googleapis.com/v1beta`. |
| apiKey | `string \| PromiseLike<string> \| (() => string \| PromiseLike<string>)` | Sent in the `x-goog-api-key` header. Defaults to `GOOGLE_GENERATIVE_AI_API_KEY`. Pass a function to resolve credentials before each request, including when keys rotate; it can return a string or a promise, and credential caching and refresh are managed by the function. |
| headers | `Record<string,string>` | Custom headers. |
| fetch | `(input: RequestInfo, init?: RequestInit) => Promise<Response>` | Custom fetch implementation. |
| generateId | `() => string` | Function to generate unique IDs. |
| name | string | Custom provider name. Defaults to `'google.generative-ai'`. |

Provider options (`providerOptions.google`, validate with `GoogleLanguageModelOptions`):

| Name | Type | Description |
| --- | --- | --- |
| cachedContent | string | Name of cached content (`cachedContents/{cachedContent}`). |
| cacheControl | `{ mode: 'OFF' }` | Request-level context caching; `{ mode: 'OFF' }` opts out of implicit cache writes on the request. |
| structuredOutputs | boolean | Enable structured output. Default `true`. When `false` Google still receives the JSON MIME type but not the schema. |
| safetySettings | `Array<{ category, threshold }>` | Categories `HARM_CATEGORY_UNSPECIFIED`, `_HATE_SPEECH`, `_DANGEROUS_CONTENT`, `_HARASSMENT`, `_SEXUALLY_EXPLICIT`, `_CIVIC_INTEGRITY`, `_JAILBREAK`, and the Vertex AI only `_IMAGE_HATE`, `_IMAGE_DANGEROUS_CONTENT`, `_IMAGE_HARASSMENT`, `_IMAGE_SEXUALLY_EXPLICIT`; thresholds `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |
| responseModalities | string[] | `TEXT`, `IMAGE`, `AUDIO`; support is model-dependent. Text only by default. |
| thinkingConfig | `{ thinkingLevel?: 'minimal' \| 'low' \| 'medium' \| 'high' \| 'xhigh'; thinkingBudget?: number; includeThoughts?: boolean }` | `thinkingLevel` for Gemini 3 and later (3.1 Pro: low / medium / high; 3 Pro: low / high; 3 Flash: minimal / low / medium / high; Gemini 4 Hydrogen and Gemini 4 Neon: low / medium / high / xhigh; `gemini-helium` also supports minimal and defaults to high); `thinkingBudget` for Gemini 2.5 (0 disables thinking if supported); `includeThoughts` returns thought summaries. |
| imageConfig | `{ aspectRatio?: string, imageSize?: string }` | Aspect ratios 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9; `imageSize` 1K (default), 2K, 4K. On models that support them (such as `gemini-nano-banana-3`) `imageConfig` also accepts `background` (`'AUTO' \| 'TRANSPARENT' \| 'OPAQUE'`; `TRANSPARENT` returns an RGBA PNG and requires PNG output), `task` (`'UPSCALE' \| 'SVG_LAYERING'`) and `imageSize: '8K'`. |
| audioTimestamp | boolean | Timestamp understanding for audio-only files. |
| mediaResolution | string | `MEDIA_RESOLUTION_UNSPECIFIED`, `_LOW`, `_MEDIUM`, `_HIGH`. |
| labels | `Record<string, string>` | Billing report labels. Vertex AI only. |
| serviceTier | `'standard' \| 'flex' \| 'priority'` | `'flex'` 50% cheaper at higher latency; `'priority'` ultra-low latency at a 75-100% premium; actual tier on `result.providerMetadata.google.serviceTier`. |
| continuationToken | string | Resumes a response that used up its `maxOutputTokens` budget (Gemini 4 long decode). |
| threshold | string | Standalone threshold setting, same values as the `safetySettings` threshold. |

Embedding options (`GoogleEmbeddingModelOptions`): `outputDimensionality` (number), `taskType` (`SEMANTIC_SIMILARITY`, `CLASSIFICATION`, `CLUSTERING`, `RETRIEVAL_DOCUMENT`, `RETRIEVAL_QUERY`, `QUESTION_ANSWERING`, `FACT_VERIFICATION`, `CODE_RETRIEVAL_QUERY`), `content` (per-value multimodal parts; `null` for text-only entries; length must match the values). Embedding models: `gemini-embedding-001` (3072 default dims, not multimodal), `gemini-embedding-2` and `gemini-embedding-2-preview` (multimodal).

Interactions options (`GoogleLanguageModelInteractionsOptions`): `previousInteractionId`, `store` (default `true`), `labels` (`Record<string, string>` sent in the top-level `labels` field, e.g. `{ safety_identifier: 'opaque_user_123' }`; Vertex AI Interactions models also read labels from `providerOptions.google`, not `providerOptions.googleVertex` or `providerOptions.vertex`), `agent`, `agentConfig` (`{ type: 'dynamic' }` or `{ type: 'deep-research', ... }`), `thinkingLevel` (`'minimal' \| 'low' \| 'medium' \| 'high' \| 'xhigh'`; overrides the top-level `reasoning` option; `xhigh` on Gemini Helium, Gemini 4 Hydrogen and Gemini 4 Neon), `thinkingSummaries` (`'auto' | 'none'`), `responseFormat` (array of text / image / audio / video entries), `imageTask` (`'upscale' \| 'svg_layering'`), `imageConfig` (deprecated), `mediaResolution` (`'low' | 'medium' | 'high' | 'ultra_high'`), `serviceTier`, `systemInstruction`, `background`, `environment` (managed agents sandbox), `pollingTimeoutMs` (default 30 minutes).

### Tools and features

```ts
const { text, sources, providerMetadata } = await generateText({
  model: google('gemini-4-argon'),
  tools: {
    google_search: google.tools.googleSearch({}),
  },
  prompt: 'List the top 5 San Francisco news from the past week.',
});
```

- Provider-defined tools: `google.tools.googleSearch` (options `searchTypes` with `webSearch` / `imageSearch`, `timeRangeFilter` with `startTime` and `endTime` in ISO 8601; grounding metadata in `providerMetadata.google.groundingMetadata` with `webSearchQueries`, `searchEntryPoint`, `groundingSupports`), `google.tools.codeExecution({})`, `google.tools.fileSearch`, `google.tools.urlContext`, `google.tools.googleMaps`, plus Enterprise Web Search and RAG Engine Grounding sections (see the official page).
- Thinking: Gemini 3+ use `thinkingConfig.thinkingLevel`; Gemini 2.5 uses `thinkingConfig.thinkingBudget`. For `gemini-4-hydrogen` use `reasoning: 'xhigh'` or `thinkingConfig: { thinkingLevel: 'xhigh' }` for maximum reasoning depth; Hydrogen defaults to `high` when the thinking level is unset. Following the November 11, 2026 update, `xhigh` matches the previous `high`, `high` matches the previous `medium`, and `medium` sits between `low` and the new `high`; `low` is unchanged. Re-run prompts tuned before that update to check reasoning quality. `gemini-4-neon` also supports `reasoning: 'xhigh'` and `thinkingConfig: { thinkingLevel: 'xhigh' }`.
- Long decode (Gemini 4 models such as `gemini-4-argon`): up to the shared 1M token context window; a single request generates at most 32,768 tokens without streaming and 65,536 with streaming; `maxOutputTokens` is a cumulative budget across requests and the provider continues automatically with a continuation token. `usage` is the sum over requests; use `providerMetadata.google.initialPromptTokenCount` for context window checks. Resume after `finishReason === 'length'` by resending the original request with `providerOptions.google.continuationToken` and a higher `maxOutputTokens`. With the Interactions API the AI SDK currently requires `background: true` for long decode (the server runs every request itself, `usage` covers all requests; set an explicit `maxOutputTokens` above 65,536 and keep `store` enabled); foreground client-side continuation is not yet supported. If `maxOutputTokens` is unset, `generateText` defaults to 32,768 tokens and `streamText` to 65,536 tokens for Interactions; reaching the limit finishes with `length`. The budget includes both thinking and output tokens; to retain the previous 64K budget for a non-streaming call set `maxOutputTokens: 65_536` explicitly. Long decode is not available with the Vertex AI Interactions API. When a response is continued automatically, `providerMetadata.google.groundingMetadataPerRequest` holds the grounding metadata from each request in order (`null` for a request without grounding metadata), keeping citation indices scoped to their original request; the existing `groundingMetadata` field keeps its behavior.
- File inputs: PDFs via `type: 'file'` parts; YouTube URLs (one per request, public or unlisted) are supported directly; pass `videoMetadata` through `providerOptions.google` on a video file part (also works with inline video data and uploaded file references) to clip a segment or control the frame rate: `startOffset` (string duration, e.g. `'60s'` or `'3.5s'`), `endOffset` (same format), `fps` (number in `(0, 24]`, default `1`); the AI SDK downloads other URLs unless they are `https://generativelanguage.googleapis.com/v1beta/files/` URLs.
- Caching: implicit caching (minimum 4096 tokens for Gemini 3 series, 2048 for Gemini 2.5 series) and explicit caching for Gemini 2.5 and 3 series; Gemini 4 Argon supports implicit caching only.
- Image outputs: Gemini image models (for example `gemini-3.1-flash-image-preview`) return images in `result.files`, or use `generateImage({ model: google.image('gemini-3.1-flash-image-preview') })` (calls the language model API with `responseModalities: ['IMAGE']`).
- Batch (experimental): every text request in a batch must use the same model; optional `webhookUrl` (the application verifies Google's dynamic webhook signature); creation bodies of 20 MB or more are uploaded as a JSONL file through the Gemini Files API.
- Realtime (experimental): `google.experimental_realtime('gemini-3.1-flash-live-preview')`; for a trusted server-owned connection `getServerWebSocketConfig()` uses the unconstrained Gemini Live endpoint with resolved API-key headers (use `createServerEventParser()` once per socket; completion-frame usage is attached to `response-done`, independently delivered usage uses `custom` events with `rawType: 'usageMetadata'` and typed `usage`, and gross totals never substitute for missing modality counts); short-lived token with `google.experimental_realtime.getToken({ model, sessionConfig })`; Live Translation with `gemini-3.5-live-translate-preview` and `providerOptions.google.translationConfig` (`targetLanguageCode` BCP-47, default `en`; `echoTargetLanguage`); `gemini-3.8-live` and `gemini-3.8-live-extended-thinking` are audio-only.
- Speech translation: `google.speechTranslation('gemini-3.5-live-translate-preview')` (streaming only, renamed from `google.translation`; the deprecated alias still exists in the package) with `streamSpeechTranslation`; source language auto-detected; 24kHz 16-bit PCM output.
- Interactions API: `google.interactions('gemini-4-argon')` targets `POST /v1beta/interactions` (server-side state, built-in tools, agent presets, managed agents). Use `google(...)` for `:generateContent` / `:streamGenerateContent` and `google.interactions(...)` for the Interactions endpoint; pick one per model instance. Metadata `providerMetadata.google.interactionId` chains turns via `previousInteractionId`.
- Gemma models (`gemma-3-27b-it`, `gemma-3-12b-it`): system instructions are prepended to the first user message.
- Interactions reasoning: use the top-level `reasoning` option with `generateText` / `streamText` on Interactions models that support thinking levels; the provider maps it to `generation_config.thinking_level` using the model's supported levels (`xhigh` on Gemini Helium, Gemini 4 Hydrogen and Gemini 4 Neon; unsupported levels fall back to a supported level with a compatibility warning; `none` maps to the lowest supported level; models without thinking-level support and agent calls warn and omit the setting; omitting it or `'provider-default'` preserves the API default; an explicit `providerOptions.google.thinkingLevel` takes precedence).

```ts
import { google } from '@ai-sdk/google';
import { generateText } from 'ai';

const { text } = await generateText({
  model: google.interactions('gemini-4-hydrogen'),
  reasoning: 'xhigh',
  prompt: 'What is AGI?',
});
```

- Speech: set `language` to a supported BCP-47 code such as `en-US` or `de-DE`; the provider forwards explicit codes unchanged as `speechConfig.languageCode` for single- and multi-speaker requests; omit it or set `'auto'` to let Gemini detect the language. Gemini TTS models do not support `speed` (passing it adds a warning to `result.warnings`).
- Decision models (experimental): `google.decisionModel('gemini-decision-2')` with `experimental_decide` calls the Gemini Decisions API directly (requires `v1beta`; on Vertex AI use the Google Vertex provider). Choice and Score answers include native probability distributions (Scores are probability-weighted positions on the zero-based ordered rubric); Boolean questions map to Google's `noul` type and expose calibrated P(true) as `probability` (`gemini-decision-1` keeps it between `0.01` and `0.99`; `gemini-decision-2` uses the full `0` to `1`). Confidence is at `result.providerMetadata.google.confidence` keyed by question ID, Score legends at `result.providerMetadata.google.legend`, usage modality details at `result.providerMetadata.google.usage`; token usage includes input tokens and zero output tokens; a safety-blocked request produces refusals surfaced as `Experimental_DecisionRefusalError`. State can contain text, JSON, images, audio, video and PDFs; every question requires instructions (a Boolean question may add `criteria: { true, false }`); Choice questions require 2-255 options, Score questions 2-255 non-empty level descriptions; question IDs 1-64 ASCII letters, digits, underscores or hyphens; Choice option IDs 1-128 characters without leading or trailing whitespace (Google sorts Choice IDs alphabetically and breaks exact probability ties in that order). `maxOutputTokens`, `reasoning` and `providerOptions.google.thinkingConfig` are unsupported and produce warnings; decisions do not use structured output or fall back to `generateContent`; the deprecated `evaluationModel` factory and `doEvaluate` method remain aliases.
- Extraction models (experimental): `google.extractionModel('gemini-4-hydrogen')` with `experimental_extract` wraps a Google language model and uses the Gemini API's structured output to extract typed fields in one call; returns `null` when the state has no value for a field and does not return `pNull`, `confidence`, `guess` or `source`; image and PDF files are passed to the language model, which must support them; requests `reasoning: 'none'` by default and forwards `providerOptions.google`.

```ts
import { google } from '@ai-sdk/google';
import { experimental_extract } from 'ai';

const { answers } = await experimental_extract({
  model: google.extractionModel('gemini-4-hydrogen'),
  referenceDate: '2026-11-11',
  state: 'Invoice INV-2041. Total due $1,250.00 by March 3.',
  fields: {
    invoiceNumber: { type: 'text', instructions: 'The invoice number' },
    total: { type: 'number', instructions: 'Total due', decimals: 2 },
    dueDate: { type: 'date', instructions: 'Payment due date' },
  },
});
```

### Agentic video understanding

With `google(...)` set `mediaProcessing: 'AGENTIC'` on the video file part (`GoogleFilePartOptions`; `'STATIC'` for fixed-rate sampling) so supported models navigate the timeline instead of sampling the whole video up front. `processing: 'agentic'` applies to `google.interactions(...)` only. `'auto'` (`processing: 'auto'` on Interactions, `mediaProcessing: 'AUTO'` with `google(...)`) on Gemini Helium uses static processing for short videos and agentic for long ones; for PDFs Helium defaults to rendered pages only (use `processing: { type: 'static', pageOptions: { contentLayers: ['page_image', 'page_text'] } }` to include embedded text).

```ts
import { google, type GoogleFilePartOptions } from '@ai-sdk/google';
import { generateText } from 'ai';
import fs from 'node:fs';

const result = await generateText({
  model: google('gemini-3.8-flash'),
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'file',
          data: fs.readFileSync('./data/video.mp4'),
          mediaType: 'video/mp4',
          providerOptions: {
            google: {
              mediaProcessing: 'AGENTIC',
            } satisfies GoogleFilePartOptions,
          },
        },
        {
          type: 'text',
          text: 'Identify the three most important moments in this video.',
        },
      ],
    },
  ],
});
```

### Live video input and Live Interactions API

Gemini Live models take camera or screen frames with the `input-video-append` client event (about one frame per second; faster frames are dropped). `gemini-live-1` and `gemini-live-duplex-1` run on the Live Interactions API; without `api: 'interactions'`, `.experimental_realtime()` returns the Gemini Live API model.

```ts
import { google } from '@ai-sdk/google';

// Turn-based conversation with barge-in (default)
const live = google.experimental_realtime('gemini-live-1', {
  api: 'interactions',
});

// Full-duplex conversation: overlapping audio, no turn boundaries
const duplex = google.experimental_realtime('gemini-live-duplex-1', {
  api: 'interactions',
  conversation: 'continuous',
});
```

They support server-owned WebSocket connections (`getServerWebSocketConfig()` returns `/v1beta/interactions/live` with your API key header): one model instance per connection, because the first `session-update` creates the interaction and later ones update it; `session-close` completes it and the server confirms with `session-closed`. [`experimental_connectRealtime`](../media/connect-realtime.md) handles the socket.

```ts
import {
  google,
  type Experimental_GoogleInteractionsRealtimeModelOptions as GoogleInteractionsRealtimeModelOptions,
} from '@ai-sdk/google';

const sessionConfig = {
  instructions: 'You are a concise voice assistant.',
  voice: 'Kore',
  providerOptions: {
    google: {
      language: 'en-US',
      googleSearch: true,
      thinkingConfig: { thinkingLevel: 'low' },
    } satisfies GoogleInteractionsRealtimeModelOptions,
  },
};
```

Options: `language` (speech language such as `en-US`), `googleSearch`, `thinkingConfig.thinkingLevel` (`'minimal' | 'low' | 'medium' | 'high'`; `gemini-live-1` defaults to `minimal`; `gemini-live-duplex-1` to `medium` and rejects `minimal`).

| Capability | `turn-based` (`gemini-live-1`) | `continuous` (`gemini-live-duplex-1`) |
| --- | --- | --- |
| Model audio events | `audio-delta` / `audio-done` per response | `audio-chunk` |
| Text input | Supported | Not supported |
| Manual turn detection | `turnDetection: { type: 'disabled' }` | Not supported |
| Mid-session `session-update` | `instructions` and `tools` | Custom function `tools` only |
| Session time (`session-usage`) | Not reported | Cumulative seconds |

With manual turn detection `input-audio-clear` starts a user turn and `input-audio-commit` ends it. Over WebSocket `gemini-live-duplex-1` needs a continuous audio stream (send silence when the user is quiet) until you close. WebRTC and browser client secrets are not supported yet for the Live Interactions API.

### Decision models and visual resolution

| Model | Boolean probability | Score confidence |
| --- | --- | --- |
| `gemini-decision-2` | `0` to `1` | How tightly the distribution clusters on score |
| `gemini-decision-1` | `0.01` to `0.99` | Probability of the most likely level |

Both accept up to 1,000 questions and 262,144 input tokens per call. When switching from `gemini-decision-1` to `-2`, re-tune thresholds on labeled examples; read `probabilities` for the most likely Score level.

Set how Gemini reads images, PDFs and video with `providerOptions.google.resolution` on the file part (`'low' | 'medium' | 'high' | 'ultra_high'`), or `mediaResolution` on the call as the default. `ultra_high` is images only; `resolution` on audio throws `InvalidArgumentError`; avoid `ultra_high` as the default when the state contains PDFs or video.

```ts
import {
  google,
  type GoogleDecisionFileOptions,
  type GoogleDecisionModelOptions,
} from '@ai-sdk/google';
import { experimental_decide } from 'ai';
import { readFileSync } from 'node:fs';

const { answers } = await experimental_decide({
  model: google.decisionModel('gemini-decision-1'),
  state: [
    {
      type: 'file',
      mediaType: 'image/png',
      data: readFileSync('./receipt.png'),
      providerOptions: {
        google: {
          resolution: 'ultra_high',
        } satisfies GoogleDecisionFileOptions,
      },
    },
    {
      type: 'file',
      mediaType: 'application/pdf',
      data: readFileSync('./contract.pdf'),
    },
  ],
  questions: {
    signed: { type: 'boolean', instructions: 'Is the contract signed?' },
  },
  providerOptions: {
    google: {
      mediaResolution: 'low',
    } satisfies GoogleDecisionModelOptions,
  },
});
```

## Notes

- Schema limitations: the API supports a subset of JSON Schema; very large or deeply nested schemas may fail with the generic error `Request contains an invalid argument.`. Simplify the schema, use `jsonSchema` with custom validation, or set `structuredOutputs: false` and describe the schema in the prompt (the AI SDK still validates the response against `Output.object`).
- Forward compatibility: unrecognized `gemini-*` model IDs and `-latest` aliases are treated like the newest supported Gemini generation (Gemini 3 request behavior for provider-defined and mixed tools, `thinkingLevel`, multimodal function responses, thought signatures); the model must still support each feature in the Google API.
- Long decode: dropped streams are not resumed automatically; retry from the start. Complex requests can run for several minutes (allow HTTP read timeouts of at least 15 to 20 minutes). Provider metadata is per call; keep thought signatures unchanged.
- Batch and realtime are experimental and may change in patch releases.
- Model IDs and capability tables are copied as written in the source (not exhaustive; any provider model ID string is accepted). Package version at the pinned tag: `@ai-sdk/google` 4.0.149. The capability table (ai@7.1.4) adds `gemini-4-neon` (all capabilities supported) and `gemini-nano-banana-3` (Image Input and Google Search only), now marks `gemini-nano-banana-2.1` as supporting Object Generation, Tool Usage and Tool Streaming, marks URL Context as not supported for `gemini-3.1-flash-image-preview` and `gemini-3-pro-image-preview`, and no longer lists `gemini-3-pro-preview`, `gemini-2.0-flash` and `gemini-2.5-flash-lite-preview-06-17`. `gemini-nano-banana-3` is also added to the image model aspect-ratio table. `googleModelCapabilities(modelId)` (exported from `@ai-sdk/google`) looks up a model's declared capabilities and provider options grouped by endpoint; capability details not declared in the catalog are omitted.
- URL context metadata: `urlMetadata` is `{ retrievedUrl: string; urlRetrievalStatus?: string | null }[] | null`; `urlRetrievalStatus` is now optional.
- Source inconsistency: the official Interactions option list still says `thinkingLevel: 'xhigh'` is only supported by Gemini 4 Hydrogen and Gemini 4 Neon, while the reasoning text on the same page also lists Gemini Helium. This page follows the reasoning text.
- Capability table (ai@7.1.19) adds `gemini-helium` (all capabilities supported).
- Mask-constrained edits: send the image to edit and a binary PNG mask of the same size as file parts; only the white pixels of the mask change. With GenerateContent models mark them with `imageMetadata: { referenceType: 'BASE_IMAGE' | 'MASK' }` (`GoogleFilePartOptions`); with Interactions use `referenceType: 'base_image' | 'mask'` (`GoogleInteractionsFileOptions`, image parts only, ignored with a warning elsewhere).

```ts
import {
  google,
  type GoogleFilePartOptions,
  type GoogleLanguageModelOptions,
} from '@ai-sdk/google';
import { generateText } from 'ai';
import { readFileSync } from 'node:fs';

const result = await generateText({
  model: google('gemini-nano-banana-3'),
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'file',
          data: readFileSync('lounge.png'),
          mediaType: 'image/png',
          providerOptions: {
            google: {
              imageMetadata: { referenceType: 'BASE_IMAGE' },
            } satisfies GoogleFilePartOptions,
          },
        },
        {
          type: 'file',
          data: readFileSync('lounge-mask.png'),
          mediaType: 'image/png',
          providerOptions: {
            google: {
              imageMetadata: { referenceType: 'MASK' },
            } satisfies GoogleFilePartOptions,
          },
        },
        { type: 'text', text: 'Add a pink flamingo floating in the pool.' },
      ],
    },
  ],
  providerOptions: {
    google: {
      responseModalities: ['TEXT', 'IMAGE'],
    } satisfies GoogleLanguageModelOptions,
  },
});
```

- Interactions image options (models such as `gemini-nano-banana-3`): set `background` on the `{ type: 'image' }` entry of `responseFormat` (`'transparent'` returns an RGBA PNG and needs PNG output, `'opaque'`, `'auto'` default); the entry also accepts `imageSize: '8K'`. `imageTask` is sent as `generation_config.image_config.task`: `upscale` enlarges each input image to the entry's `imageSize` (`'2K'`, `'4K'`, `'8K'`; send images only, no text prompt, no `aspectRatio`; one output image per input), `svg_layering` returns a self-contained layered SVG (`image/svg+xml`) followed by a flattened PNG preview in `result.files` (single-turn only, no tools).

```ts
const result = await generateText({
  model: google.interactions('gemini-nano-banana-3'),
  prompt: 'A brass steampunk compass game icon with crisp silhouette edges.',
  providerOptions: {
    google: {
      responseFormat: [
        { type: 'image', background: 'transparent', imageSize: '2K' },
      ],
    } satisfies GoogleLanguageModelInteractionsOptions,
  },
});
```

- Mid-conversation system instructions (preview; Interactions API, `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-hydrogen`, `v1beta` only): add instructions without changing the cached prefix by placing a trusted system message directly before a user message (requires `allowSystemInMessages: true`). Later system messages become `system_input` steps; baseline `instructions` stay separate. With `previousInteractionId` and only the new turn, mark the message with `providerOptions: { google: { systemInput: true } }` (`GoogleInteractionsSystemMessageOptions`). To update function tools set `addedTools` / `removedTools` in the same message's Google options; keep all referenced functions registered and active in the SDK, set `providerOptions.google.omitFromRequestTools: true` on newly introduced tools (`GoogleInteractionsToolOptions`), keep the original top-level tools list unchanged on later requests, and use automatic tool choice (`toolChoice: 'none'` rejects updates). Updates need text or tool changes and a following non-empty user message; consecutive updates are combined; only function tool updates are supported.

```ts
const result = await generateText({
  model: google.interactions('gemini-4-hydrogen'),
  instructions: 'Answer briefly.',
  allowSystemInMessages: true,
  messages: [
    { role: 'user', content: 'Say hello.' },
    { role: 'assistant', content: 'Hello!' },
    { role: 'system', content: 'From now on, answer only in Spanish.' },
    { role: 'user', content: 'Say hello again.' },
  ],
});
```

- File slicing: Gemini can load only the part of a file a prompt needs (PDF, Word `.docx` / `.dotx` / `.doc`, PowerPoint `.pptx` / `.ppt`, Excel `.xlsx` / `.xls`, OpenDocument `.odt` / `.odp` / `.ods`, audio, video): select pages, spreadsheet cells or time ranges and content layers; Google slices server-side and bills only the selected slice. Works with Gemini 3 and Gemini 4 models; older models (Gemini 2.5) ignore the options and process the whole file. Limits apply to the whole file: 50 MB per file, 1,000 pages per PDF, 2,000 pages or slides per Office / OpenDocument file, 50,000 cells per sheet. Use the full media type for Office files. Interactions: `GoogleInteractionsFileOptions` under `providerOptions.google` on the file part: `resolution` (`'low' | 'medium' | 'high'`, overrides `mediaResolution`; page images about 280 / 560 / 1,120 tokens per page, default `'medium'`), `processing` (`'agentic'`, `'static'` or an object with `type: 'static'`) with `pageOptions` (`startPage`, `endPage`, `contentLayers` `'page_text'` / `'page_image'`; 1-based, inclusive), `spreadsheetOptions` (`sheetIndex`, `visibleCells` as an A1 cell or range such as `'A1:C5'` (row-only ranges such as `'1:10'` unsupported), `contentLayers` `'data'` / `'formulas'` / `'visual'`; one options object per file part, repeat the part for several sheets), `startOffset` / `endOffset` (seconds, converted to duration strings), `fps` (greater than 0, at most 24) and video `contentLayers` (`'frames'`, `'audio'`, `'transcript'`).

```ts
const result = await generateText({
  model: google.interactions('gemini-4-hydrogen'),
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'file',
          data: readFileSync('quarterly-report.pdf'),
          mediaType: 'application/pdf',
          providerOptions: {
            google: {
              resolution: 'high',
              processing: {
                type: 'static',
                pageOptions: {
                  startPage: 3,
                  endPage: 7,
                  contentLayers: ['page_image', 'page_text'],
                },
              },
            } satisfies GoogleInteractionsFileOptions,
          },
        },
        {
          type: 'text',
          text: 'Summarize the revenue chart and footnotes on these pages.',
        },
      ],
    },
  ],
});
```

- Default file selection without slicing options: PDFs include all pages as images and text; Gemini 4 models receive Word, PowerPoint and OpenDocument documents as page images, Gemini 3 models receive DOCX, DOTX, ODT and PPTX as extracted text and DOC, PPT and ODP as page images (document processing options without content layers default to page images); spreadsheets include every sheet (Gemini 4: data, formulas and sheet names; Gemini 3: only the values of XLSX / XLS); an end page beyond the document is clamped, a start page beyond it gives an empty selection, a sheet index beyond the workbook is rejected; video defaults to frames and audio at one frame per second.
- GenerateContent slicing (`google('gemini-4-hydrogen')`, `GoogleFilePartOptions` on the file part, `v1beta` only; a custom `v1` base URL rejects them): `documentMetadata` (`startPage`, `endPage`, `contentLayers: ['PAGE_TEXT', 'PAGE_IMAGE']`), `spreadsheetMetadata` (`sheetIndex`, `visibleCells`, `contentLayers: ['DATA', 'FORMULAS', 'VISUAL']`), `audioMetadata` (`startOffset`, `endOffset` duration strings), `videoMetadata` (`startOffset`, `endOffset`, `fps`, `contentLayers: ['FRAMES', 'AUDIO', 'TRANSCRIPT']`); `mediaResolution: { level: 'MEDIA_RESOLUTION_LOW' | '_MEDIUM' | '_HIGH' }` on the same object (documents do not support ultra-high).

```ts
import { type GoogleFilePartOptions } from '@ai-sdk/google';

const googleFileOptions = {
  documentMetadata: {
    startPage: 3,
    endPage: 7,
    contentLayers: ['PAGE_TEXT'],
  },
} satisfies GoogleFilePartOptions;
```

- File selections from tools: use slicing options on individual file parts in a tool's `toModelOutput` content so the model decides which pages, cells or clips to load (Gemini also receives the page count and worksheet names). GenerateContent selections are sent inside `functionResponse.parts`; Interactions sends each tool result as a top-level `function_result` block with files inside `function_result.result`. With GenerateContent use `documentMetadata: output` in the returned file's Google options.
- Remote MCP servers: `google.tools.mcpServer({ name, url, headers?, allowedTools? })` (Interactions; replaces the former `google.mcp_server` provider-tool entry) connects a remote MCP server; header values are sent to the Gemini API and redacted from telemetry (hand-built definitions do not carry the redaction); Google Vertex Interactions models use `googleVertex.tools.mcpServer`.

```ts
const { text } = await generateText({
  model: google.interactions('gemini-4-argon'),
  tools: {
    mcp_server: google.tools.mcpServer({
      name: 'local-mcp',
      url: 'https://example.com/mcp',
      headers: { Authorization: `Bearer ${process.env.MCP_TOKEN}` },
      allowedTools: ['getWeather'],
    }),
  },
  prompt: 'What is the weather in San Francisco right now?',
});
```

- Source: https://ai-sdk.dev/providers/ai-sdk-providers/google (ai@7.1.19, retrieved 2026-12-24)
- This is the AI SDK provider package; it is not a reference for the raw Gemini / Vertex APIs, and no dedicated Google API skill exists in this repository.

## Related

- [AI SDK Providers](./ai-sdk-providers.md)
- [AI Gateway](./ai-gateway.md)
- [Provider & Model Management](./provider-management.md)
