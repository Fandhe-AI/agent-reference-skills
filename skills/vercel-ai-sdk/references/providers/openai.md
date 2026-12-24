---
source: https://ai-sdk.dev/providers/ai-sdk-providers/openai
---

# OpenAI

The `@ai-sdk/openai` provider: language models for the OpenAI Responses, Chat and Completion APIs, plus embedding, image, transcription, speech translation, speech, realtime and decision models.

## Signature / Usage

```bash
npm i @ai-sdk/openai
```

```ts
import { openai } from '@ai-sdk/openai';
import { generateText } from 'ai';

const { text } = await generateText({
  model: openai('gpt-6-astra'),
  prompt: 'Write a vegetarian lasagna recipe for 4 people.',
});
```

Customized instance:

```ts
import { createOpenAI } from '@ai-sdk/openai';

const openai = createOpenAI({
  // custom settings, e.g.
  headers: {
    'header-name': 'header-value',
  },
});
```

Factories: `openai(id)` / `openai.responses(id)` (Responses API, the default since AI SDK 5), `openai.chat(id)`, `openai.completion(id)` (only `gpt-3.5-turbo-instruct`), `openai.embedding(id)`, `openai.image(id)`, `openai.transcription(id)`, `openai.speechTranslation(id)`, `openai.speech(id)`, `openai.experimental_realtime(id)`, `openai.decisionModel(id)`, `openai.extractionModel(id)`, `openai.files()` and `openai.tools.*`.

## Options / Props

`createOpenAI` settings (all optional):

| Name | Type | Description |
| --- | --- | --- |
| batchResultDownloads | object | Settings for downloading JSON Lines batch results (`maxLineBytes`: default 64 MiB). Oversized rows throw `DownloadError`. |
| baseURL | string | URL prefix for API calls (proxies). Defaults to `OPENAI_BASE_URL`, then `https://api.openai.com/v1`. `openai('id')` uses the Responses API; for Chat Completions-only endpoints use `openai.chat('id')` or the OpenAI-compatible provider. |
| apiKey | `string \| PromiseLike<string> \| (() => string \| PromiseLike<string>)` | Sent in the `Authorization` header. Defaults to `OPENAI_API_KEY`. A function is called before each request and may return a promise; use it to supply refreshed credentials (a promise value resolves to the same key each time). |
| name | string | Provider name; defaults to `openai`. |
| organization | string | OpenAI Organization. |
| project | string | OpenAI project. |
| headers | `Record<string,string>` | Custom headers. |
| fetch | `(input: RequestInfo, init?: RequestInit) => Promise<Response>` | Custom fetch (defaults to global `fetch`). Also used to download remote input images and masks before uploading them to OpenAI; for untrusted URLs on Node.js pass a `guarded-fetch` transport. |

Responses provider options (`providerOptions.openai`, validate with `OpenAILanguageModelResponsesOptions`):

| Name | Type | Description |
| --- | --- | --- |
| parallelToolCalls | boolean | Parallel tool calls. Defaults to `true`. |
| store | boolean | Store the generation. Defaults to `true`. |
| passThroughUnsupportedFiles | boolean | Pass non-image file types as generic input files. Defaults to `false` (inline files restricted to images and PDFs). |
| maxToolCalls | integer | Max total calls to built-in tools in a response (across all built-in tools). |
| metadata | `Record<string, string>` | Metadata to store with the generation. |
| conversation | string | ID of an OpenAI Conversation to continue (create it first via the OpenAI API). Cannot be used with `previousResponseId`. |
| previousResponseId | string | ID of the previous response to continue a conversation. |
| instructions | string | Instructions for the model; can change the system/developer message when using `previousResponseId`. |
| logprobs | `boolean \| number` | Log probabilities (number 1-20 = top n). Increases response size. |
| user | string | End-user identifier for abuse monitoring. |
| reasoningEffort | `'none' \| 'minimal' \| 'low' \| 'medium' \| 'high' \| 'xhigh' \| 'max'` | Reasoning effort. Defaults to `medium`. Supported values vary by model. |
| reasoningEffortUpdate | `'none' \| 'low' \| 'medium' \| 'high' \| 'xhigh' \| 'max'` | GPT-6 and later: update reasoning effort starting with the current response, preserving the prompt prefix for caching. Requires standard single-agent mode; cannot be combined with automatic compaction or automatic truncation. |
| reasoningMode | `'standard' \| 'pro'` | How much model work is performed before the final answer; use `'pro'` for difficult tasks where quality matters more than latency. GPT-5, GPT-5 mini/nano, GPT-5.1, GPT-5.2, GPT-5.4 (including mini/nano) and GPT-5.5 accept only `'standard'`; GPT-5.2 Pro and GPT-5.4 Pro accept only `'pro'`; GPT-5.6 and GPT-6 models accept both. |
| reasoningContext | `'auto' \| 'current_turn' \| 'all_turns'` | GPT-5.6: which reasoning items can be reused; effective value returned as `providerMetadata.openai.reasoningContext`. GPT-5, GPT-5 mini/nano, GPT-5.1, GPT-5.2 and GPT-5.2 Pro accept only `'auto'` and `'current_turn'`. |
| reasoningSummary | `'auto' \| 'detailed' \| null` | Whether the model returns its reasoning. Defaults to `'detailed'` when `reasoningEffort` is not `'none'`; `null` omits summaries. |
| strictJsonSchema | boolean | Strict JSON schema validation. Defaults to `true`. |
| textFormat | object | Overrides the request-level `text.format` while keeping `Output` parsing and validation unchanged: `{ type: 'text' }` or `{ type: 'json_schema', name, schema, description?, strict? }`. Keep the original format unchanged when replaying message-level `textFormatUpdate` controls. |
| serviceTier | `'auto' \| 'flex' \| 'priority' \| 'fast' \| 'ultrafast' \| 'default'` | Service tier. Defaults to `'auto'`. `'flex'` 50% cheaper at higher latency; `'fast'` is the newer name for `'priority'`; `'ultrafast'` access-controlled (`gpt-6-astra`, `gpt-6.1-sol`, `gpt-6.2-astra`, `gpt-6.2-sol`; `gpt-5.6-sol` does not accept it; GPT-6.3 Astra supports `'fast'` but not `'ultrafast'`). |
| textVerbosity | `'low' \| 'medium' \| 'high'` | Response verbosity. Defaults to `'medium'`. GPT-4.1, GPT-4.1 mini/nano, GPT-4o and GPT-4o mini accept only `'medium'`. |
| include | `Array<string>` | Extra content: `['file_search_call.results']`, `['message.output_text.logprobs']`, `['reasoning.encrypted_content']`. |
| truncation | string | `auto` drops items from the start when over context; `disabled` (default) fails with 400. |
| promptCacheKey | string | Cache key for manual prompt caching control. |
| promptCacheOptions | object | GPT-5.6+: `mode` `'implicit'` or `'explicit'`; `ttl` minimum cache lifetime `'30m'` (default) or `'12h'` (12-hour writes are billed at a higher rate; Chat models only support `'30m'`); `prewarm: true` writes the prompt to the cache without generating output; `comparisonResponseId` (a recent completed response ID from the same organization) requests cache diagnostics. |
| promptCacheRetention | `'in_memory' \| '24h'` | Legacy prompt cache retention policy. GPT-5.5 and GPT-5.6 models accept only `'24h'` (`'in_memory'` is not supported on them); GPT-5.6 also supports `promptCacheOptions.ttl`; for GPT-6 models use `promptCacheOptions.ttl` instead. |
| safetyIdentifier | string | Stable per-user identifier for policy-violation detection. |
| systemMessageMode | `'system' \| 'developer' \| 'remove'` | Role of the system message. Reasoning models convert `system` to `developer` by default. |
| forceReasoning | boolean | Treat the model as a reasoning model (for "stealth" reasoning models via a custom baseURL). |
| contextManagement | `Array<object>` | Server-side compaction: `{ type: 'compaction', compactThreshold: number }`. |
| compactionTrigger | boolean | Explicit server-side compaction; appends `{ type: 'compaction_trigger' }` to the Responses input. |
| allowedTools | `{ toolNames: string[], mode?: 'auto' \| 'required' }` | Restrict which declared tools the model may call while keeping the full tool list byte-identical (preserves prompt cache); Responses API only; overrides request-level `toolChoice`. |

Chat provider options (`OpenAILanguageModelChatOptions`): `logitBias`, `logprobs`, `parallelToolCalls`, `user`, `reasoningEffort`, `maxCompletionTokens`, `store`, `metadata`, `prediction`, `serviceTier`, `strictJsonSchema` (default `true`), `textVerbosity`, `promptCacheKey`, `promptCacheOptions`, `promptCacheRetention`, `safetyIdentifier`, `systemMessageMode`, `forceReasoning`. Completion options (`OpenAILanguageModelCompletionOptions`): `echo`, `logitBias`, `logprobs`, `suffix`, `user`. Embedding options (`OpenAIEmbeddingModelOptions`): `dimensions`, `user`. Speech options (`OpenAISpeechModelOptions`): `instructions` (not for `tts-1` / `tts-1-hd`), `speed` (0.25 to 4.0, default 1.0). Transcription options (`OpenAITranscriptionModelOptions`): `timestampGranularities` (`['word']`, `['segment']` default, or both), `language` (ISO-639-1), `prompt`, `temperature` (default 0), `include`, `responseFormat` (`'json' \| 'verbose_json' \| 'diarized_json'`), `chunkingStrategy` (`'auto'` or `{ type: 'server_vad', threshold, prefixPaddingMs, silenceDurationMs }`), `streaming` (`delay`, `include`; for `streamTranscription`).

Responses metadata (`OpenaiResponsesProviderMetadata`): `responseId`, `logprobs`, `serviceTier`, `reasoningContext`, `promptCacheDiagnostics` (optional cache comparison result with `type` and, when supplied by OpenAI, `reason`, `cache_missed_tokens`, `comparison_reusable_tokens`; available on generation, streaming and batch results), `inputTransformations` (optional; input items OpenAI changed before generation, such as dropped reasoning items; each entry has `type`, `action`, `reason` and, when supplied by OpenAI, `id`; available on generation, streaming and batch results). Chat message provider options (`OpenAIChatMessageProviderOptions`): `name`.

### Built-in tools (Responses API)

```ts
const result = await generateText({
  model: openai('gpt-6-astra'),
  prompt: 'What happened in San Francisco last week?',
  tools: {
    web_search: openai.tools.webSearch({
      searchContextSize: 'high',
      filters: {
        allowedDomains: ['sfchronicle.com', 'sfgate.com'],
      },
    }),
  },
  // Force web search tool (optional):
  toolChoice: { type: 'tool', toolName: 'web_search' },
});
```

| Tool | Notes |
| --- | --- |
| `openai.tools.webSearch` | `openai.tools.webSearchPreview()` is deprecated; use `webSearch()` (the `searchContextSize` and `userLocation` options are supported by both). Options: `externalWebAccess` (default `true`), `searchContextSize` (`'low' \| 'medium' \| 'high'`), `searchContentTypes` (`('text' \| 'image')[]`; `'image'` returns structured image results), `imageSettings` (`maxResults` at least 1, `caption`), `userLocation` (`type: 'approximate'`, country, city, region, timezone), `filters.allowedDomains` / `blockedDomains` (up to 100 each, no HTTP/HTTPS prefix). `result.sources` exposes URLs; inline citations on `text.citations`. |
| `openai.tools.fileSearch` | `vectorStoreIds`, `maxNumResults`, `filters` (comparison `eq/ne/gt/gte/lt/lte/in/nin`, compound `and`/`or`), `ranking` (`ranker`, `scoreThreshold`); `include: ['file_search_call.results']`. |
| `openai.tools.imageGeneration` | e.g. `{ outputFormat: 'webp', quality: 'low' }`; `store: false` makes earlier generated images inaccessible. `gpt-image-2.5-flare` / `gpt-image-2.5-sunburst` needed for `xhigh` / `max` quality. |
| `openai.tools.codeInterpreter` | `container`: a container ID string to reuse an existing container, or a configuration object to create a new one: `fileIds` (string[]), `memoryLimit` (`'1g' \| '4g' \| '16g' \| '64g'`), `networkPolicy` (`{ type: 'disabled' }` or `{ type: 'allowlist', allowedDomains, domainSecrets? }`). The organization's hosted tool settings must permit the requested network policy; an allowlist request cannot enable networking when the organization disables it. |
| `openai.tools.mcp` | `serverLabel` (required), exactly one of `serverUrl`, `connectorId` or `tunnelId` (configured OpenAI Secure MCP tunnel; cannot be combined with the others), `serverDescription`, `allowedTools` (names array or `{ readOnly, toolNames }`), `authorization`, `headers`, `requireApproval` (`'always' \| 'never' \| { never: { toolNames } }`). |
| `openai.tools.computer` | `execute({ actions, pendingSafetyChecks, status })` returns `{ output: { type: 'computer_screenshot', imageUrl \| fileId, detail }, acknowledgedSafetyChecks }`; actions: click, double_click, drag, keypress, move, screenshot, scroll, type, wait. |
| `openai.tools.localShell` | For Codex models; `execute({ action })` returns `{ output }`. |
| `openai.tools.shell` | Environments: local (default, `execute` returns stdout / stderr / outcome), `containerAuto` (`fileIds`, `memoryLimit` `'1g' \| '4g' \| '16g' \| '64g'`, `networkPolicy` disabled / allowlist with `domainSecrets`, `skills`), `containerReference` (`containerId`). |
| `openai.tools.applyPatch` | For GPT-5.1 models; `execute({ callId, operation })` returns `{ status: 'completed' \| 'failed', output? }`. |
| `openai.tools.toolSearch` | Hosted (no args; mark tools with `providerOptions.openai.deferLoading: true`) or client (`execution: 'client'`, `description`, `parameters`, `execute`). Namespaces via `providerOptions.openai.namespace` (same `name` and `description` within a namespace). Tools discovered by your own search function can be loaded with `providerOptions.openai.additionalTools` (see below). |
| `openai.tools.customTool` | Returns a raw string optionally constrained by `format: { type: 'grammar', syntax: 'regex' \| 'lark', definition }` or `{ type: 'text' }`; optional `execute`. |
| `openai.tools.programmaticToolCalling` | Hosted JavaScript coordinating client-side function tools; opt functions in with `providerOptions.openai.allowedCallers` (`['direct']`, `['programmatic']`, both) and optional `outputSchema`. |

### Reasoning, caching and compaction

```ts
import {
  openai,
  type OpenAILanguageModelResponsesOptions,
} from '@ai-sdk/openai';
import { generateText } from 'ai';

const result = await generateText({
  model: openai.responses('gpt-6-astra'),
  messages: conversationHistory,
  providerOptions: {
    openai: {
      store: false,
      contextManagement: [{ type: 'compaction', compactThreshold: 50000 }],
    } satisfies OpenAILanguageModelResponsesOptions,
  },
});
```

- Mid-conversation effort changes: send an empty system message (`content: ''`) with `providerOptions.openai.reasoningEffortUpdate` and set `allowSystemInMessages: true`; keep request-level `reasoning` unchanged. Supported on GPT-6-family models with `reasoningMode: 'standard'`, no `contextManagement`, `truncation: 'disabled'`; updates cannot be consecutive; incompatible with automatic compaction (use `compactionTrigger`).
- Prompt caching: automatic for prompts of 1024 tokens or longer; `usage.inputTokenDetails.cacheReadTokens` (and `cacheWriteTokens` for GPT-5.6+); explicit breakpoints with `providerOptions.openai.promptCacheBreakpoint: { mode: 'explicit' }` on content blocks plus `promptCacheKey` and `promptCacheOptions`.
- Preserving reasoning across turns: OpenAI may drop reasoning items after edits to the context that precedes them, which can increase reasoning token usage and reduce output quality. Preserve the original request settings and history and append changes where possible: use positioned configuration updates (`reasoningEffortUpdate`, `textFormatUpdate`); keep tool definitions stable (use `allowedTools` or `toolChoice` to restrict calls; `activeTools` changes the request's tool definitions); append trusted system messages with `allowSystemInMessages: true` instead of replacing earlier instructions; truncate tool results and downsize images or files before first sending them; prefer OpenAI compaction (with custom compaction place summary items as late as possible).
- Changing response formats mid-conversation: append an empty system message with `providerOptions.openai.textFormatUpdate` (same shape as `textFormat`); it emits a `configuration_update` input item. Keep the original request-level `textFormat` on every call and use `Output.object` with the current schema to parse and validate. Replay all earlier update messages in their original positions; to return to plain text append `textFormatUpdate: { type: 'text' }` and omit `Output.object` on that call. `textFormat` must agree with the effective format after all updates. Works with `streamText` and `previousResponseId`; shares the `reasoningEffortUpdate` restrictions. Combine `textFormatUpdate` and `reasoningEffortUpdate` in one empty system message (consecutive configuration updates are rejected, and request-level `reasoningEffortUpdate` should be omitted when using message-level format updates). After explicit compaction append a fresh update with the desired format and effort. For an existing conversation that began without `textFormat`, match the originally emitted `text.format` exactly (schema, normalization, name default `'response'`, strictness default `true`, description).

```ts
import {
  openai,
  type OpenAIResponsesSystemMessageOptions,
} from '@ai-sdk/openai';
import { generateText, Output, zodSchema, type ModelMessage } from 'ai';
import type { JSONValue } from '@ai-sdk/provider';
import { z } from 'zod/v4';

const model = openai.responses('gpt-6-astra');
const providerOptions = {
  openai: { store: false, textFormat: { type: 'text' as const } },
};
const messages: ModelMessage[] = [
  { role: 'user', content: 'Summarize 17 red crates and 26 blue crates.' },
];
const first = await generateText({ model, messages, providerOptions });
const schema = z.object({ totalCrates: z.number().int() });

messages.push(
  ...first.responseMessages,
  {
    role: 'system',
    content: '',
    providerOptions: {
      openai: {
        textFormatUpdate: {
          type: 'json_schema',
          name: 'crate_count',
          strict: true,
          schema: (await zodSchema(schema).jsonSchema) as Record<
            string,
            JSONValue
          >,
        },
      } satisfies OpenAIResponsesSystemMessageOptions,
    },
  },
  { role: 'user', content: 'How many crates are there altogether?' },
);

const second = await generateText({
  model,
  messages,
  allowSystemInMessages: true,
  providerOptions,
  output: Output.object({ schema }),
});
console.log(second.output);
messages.push(...second.responseMessages);
```

- Cache diagnostics: set `providerOptions.openai.promptCacheOptions.comparisonResponseId` to compare the current request with an earlier response; this requests a comparison, it does not load the earlier conversation or change caching. For streams, await `result.providerMetadata` after consuming the stream. Diagnostic types include `cache_hit`, `cache_miss`, `comparison_response_not_found`, and `unavailable`; diagnostics are best effort and missing or unavailable diagnostics do not fail the generation. A `cache_hit` means no miss was detected for that comparison; it does not prove reasoning retention or that all input tokens were cached (use `result.usage.inputTokenDetails.cacheReadTokens`).

```ts
const result = await generateText({
  model: openai.responses('gpt-6-astra'),
  messages,
  providerOptions: {
    openai: {
      promptCacheOptions: { comparisonResponseId: previousResponse.id },
    },
  },
});
console.log(result.providerMetadata?.openai?.promptCacheDiagnostics);
```

- Loading tools after an ordinary tool result: attach `providerOptions.openai.additionalTools` (`OpenAIResponsesToolResultOptions`) to your own search function's tool-result part; the Responses provider preserves the ordinary result and emits an `additional_tools` item immediately after it, and replaying the same messages preserves that insertion point. To add tools elsewhere, add an empty system message with `providerOptions.openai.additionalTools` at that point (requires `allowSystemInMessages: true`; can be combined with `reasoningEffortUpdate` or `textFormatUpdate` on the same message, the configuration update coming first). `additionalTools` accepts `type: 'function'` (`name`, `parameters`, optional `description`, `strict`, `defer_loading`), `type: 'custom'` (`name`, optional `description`, `format`) and `type: 'namespace'` (`name`, `description`, non-empty `tools` list of function definitions); an empty array emits no item. Mark the matching SDK tool with `providerOptions.openai.omitFromRequestTools: true` (`OpenAIToolOptions`) to omit only its top-level Responses tool definition; keep it in `tools` and `activeTools`, and use automatic tool choice for these functions (OpenAI cannot force or allow-list a tool absent from the top-level list). Supported for `generateText` and `streamText` (for streaming append `await result.responseMessages` when replaying); direct `@ai-sdk/openai` Responses requests only, AI Gateway support is not guaranteed.

```ts
import {
  openai,
  type OpenAIResponsesSystemMessageOptions,
} from '@ai-sdk/openai';

messages.push(
  {
    role: 'system',
    content: '',
    providerOptions: {
      openai: {
        additionalTools: [
          {
            type: 'function',
            name: 'get_weather',
            description: 'Get the weather for a city.',
            parameters: {
              type: 'object',
              properties: { city: { type: 'string' } },
              required: ['city'],
              additionalProperties: false,
            },
          },
        ],
      } satisfies OpenAIResponsesSystemMessageOptions,
    },
  },
  { role: 'user', content: 'What is the weather in Rome?' },
);

await generateText({
  model: openai.responses('gpt-5.4'),
  tools, // includes get_weather with omitFromRequestTools: true
  messages,
  allowSystemInMessages: true,
});
```

- Async tool calling (GPT-6 Astra and later): `providerOptions.openai.async: true` on a function tool (`OpenAIToolOptions`); the result is sent in a later request with the original `toolCallId`.
- WebSocket transport: `createWebSocketFetch()` from `ai-sdk-openai-websocket-fetch` passed as `createOpenAI({ fetch })`; only streaming `POST /responses` goes over the WebSocket.
- Prompt cache breakpoints on Responses models can set their own `ttl` (for example `{ mode: 'explicit', ttl: '12h' }`) to override the request-level `promptCacheOptions.ttl`.
- Image detail: `providerOptions.openai.imageDetail` (`'low' \| 'high' \| 'auto' \| 'original'`) on a file part.

### Image search results

```ts
const result = await generateText({
  model: openai('gpt-6-luna'),
  prompt: 'Search for photos of the Golden Gate Bridge at sunset.',
  tools: {
    web_search: openai.tools.webSearch({
      searchContentTypes: ['image', 'text'],
      imageSettings: {
        maxResults: 3,
        caption: true,
      },
    }),
  },
});

for (const toolResult of result.toolResults) {
  if (!toolResult.dynamic && toolResult.toolName === 'web_search') {
    const images = toolResult.output.results?.filter(
      item => item.type === 'imageResult',
    );
    console.log(images);
  }
}
```

When `web_search_call.results` is included (automatically with `'image'`, or through `providerOptions.openai.include`), `toolResult.output.results` contains `imageResult` entries (`imageUrl`, `sourceWebsiteUrl`, optional `thumbnailUrl`, `caption`, dimensions) and/or `textResult` entries (`url`, `title`, `snippet`).

### Video understanding

`gpt-6.3-astra` only, Responses API only (other models and Chat Completions reject it). Use `openai.tools.videoRead` with `video/*` file parts.

- Hosted (`execution: 'server'`): upload with `purpose: 'user_data'`, pass the `providerReference` as a `video/*` file part, include `openai.tools.videoRead({ execution: 'server' })`; for a follow-up on a stored response pass `previousResponseId` and send only the new question.
- Client (`execution: 'client'`): defaults to `store: false` when `conversation` is omitted; omit `previousResponseId`; the file part passes a client `video_id` that you choose (`reference: { openai: 'checkout' }`), not a Files API ID; `execute` must handle both `metadata` (duration, frame dimensions, source fps, audio flag) and `read` requests:

Adapted (not in the official docs): the official example uses `stepCountIs`, which v7 renamed to `isStepCount`; the import and call below use the new name.

```ts
import { openai } from '@ai-sdk/openai';
import { generateText, isStepCount } from 'ai';

const result = await generateText({
  model: openai('gpt-6.3-astra'),
  stopWhen: isStepCount(5),
  tools: {
    video_read: openai.tools.videoRead({
      execution: 'client',
      execute: async input => {
        if (input.type === 'metadata') {
          return {
            type: 'metadata',
            output: {
              durationSeconds: 12,
              width: 1920,
              height: 1080,
              sourceFps: 30,
              hasAudio: true,
            },
          };
        }

        return {
          type: 'read',
          output: {
            frames: [
              {
                timestampSeconds: input.startSeconds ?? 0,
                imageUrl: 'data:image/jpeg;base64,...',
              },
            ],
          },
        };
      },
    }),
  },
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'file',
          mediaType: 'video/mp4',
          data: { type: 'reference', reference: { openai: 'checkout' } },
          providerOptions: { openai: { execution: 'client' } },
        },
        { type: 'text', text: 'What happens between 0:01 and 0:03?' },
      ],
    },
  ],
});
```

### Audio understanding

`gpt-6.3-astra` only, Responses API, `audio/*` file parts: `audio/wav`, `audio/mpeg`, `audio/mp4` (.m4a), `audio/webm`, `audio/ogg`, raw mono 16-bit little-endian `audio/pcm`. Remote audio URLs are not supported; send inline bytes / base64 or a Files API reference (`purpose: 'user_data'`). For raw PCM set `providerOptions.openai.audioFormat` with an integer `sampleRate` between 8,000 and 48,000 Hz; to cache a recording across follow-ups set `promptCacheOptions: { mode: 'explicit' }` on the request and `promptCacheBreakpoint` on the audio part:

```ts
const pcmResult = await generateText({
  model: openai('gpt-6.3-astra'),
  providerOptions: {
    openai: {
      promptCacheOptions: { mode: 'explicit' },
    },
  },
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'file',
          mediaType: 'audio/pcm',
          data: await readFile('./clip.pcm'),
          providerOptions: {
            openai: {
              audioFormat: { type: 'audio/pcm', sampleRate: 16000 },
              promptCacheBreakpoint: { mode: 'explicit' },
            },
          },
        },
        { type: 'text', text: 'What interrupted the speaker?' },
      ],
    },
  ],
});
```

### Prompt cache breakpoints on system messages

Earlier models than GPT-5.6 reject breakpoints, so the provider leaves them out and returns a warning. A breakpoint on a system message marks the end of the whole message; to cache instructions that stay the same while others change, pass them as separate system messages and set the breakpoint on the stable one:

```ts
import {
  openai,
  type OpenAILanguageModelResponsesOptions,
} from '@ai-sdk/openai';
import { generateText } from 'ai';

const { usage } = await generateText({
  model: openai('gpt-6-astra'),
  providerOptions: {
    openai: {
      promptCacheKey: 'tenant:acme:support-v1',
      promptCacheOptions: { mode: 'explicit', ttl: '30m' },
    } satisfies OpenAILanguageModelResponsesOptions,
  },
  instructions: [
    {
      role: 'system',
      content: `Stable instructions of at least 1024 tokens...`,
      providerOptions: {
        openai: {
          promptCacheBreakpoint: { mode: 'explicit' },
        },
      },
    },
    { role: 'system', content: `Today is ${new Date().toDateString()}.` },
  ],
  prompt: 'What should I do next?',
});

console.log('Cache reads:', usage.inputTokenDetails.cacheReadTokens);
console.log('Cache writes:', usage.inputTokenDetails.cacheWriteTokens);
```

### SVG image output

`outputFormat: 'svg'` (generation and editing; `gpt-image-2.6-flare` / `-sunburst`) returns `image/svg+xml`. Edits require raster inputs (PNG, JPEG, WebP); only `n: 1` per request (pass `maxImagesPerCall: 1` for several). With SVG model selection enabled on the project, `svg` (`{ model, reasoning?: { effort } }`) configures the author model. Metadata `outputFormat` can be `png`, `webp`, `jpeg`, `gif` or `svg`, and `svgUsage` reports authoring tokens. The example uses `openai` and the type `OpenAIImageModelGenerationOptions` from `@ai-sdk/openai`, and `generateImage` from `ai`.

```ts
const { image } = await generateImage({
  model: openai.image('gpt-image-2.6-flare'),
  prompt: 'A minimalist bakery logo for "Field & Flour"',
  providerOptions: {
    openai: {
      outputFormat: 'svg',
    } satisfies OpenAIImageModelGenerationOptions,
  },
});

console.log(image.mediaType); // 'image/svg+xml'
console.log(image.text); // '<svg ...>...</svg>'
```

### Other model types

- Batch (experimental): pass the OpenAI provider to the Batch API; every text request must use the same model; batch-level `providerOptions.openai` accepts `inputFileExpiresAfter` (seconds, 3600 to 2592000, default 48 hours, time to live of the uploaded input file) and `outputFileExpiresAfter` (seconds, 3600 to 2592000, measured from when each output / error file is created; OpenAI's default retention applies when omitted); the start result includes `providerMetadata.openai.inputFileId` and, when reported, `inputFileExpiresAt`, while `experimental_getBatchStatus` results and each item of `experimental_listBatches` `batches` include `outputFileId` and `errorFileId` once created (a reported file ID does not mean the file can still be downloaded); the OpenAI Batch API does not support per-batch webhooks (an unsupported warning is returned when `webhookUrl` is given).
- Realtime (experimental): `openai.experimental_realtime('gpt-realtime')` or `'gpt-live-1.2'` (`gpt-live-1`, `gpt-live-1.1`, `gpt-live-1.2`, which use Live by default: continuous conversation, websocket and webrtc transports; `gpt-realtime`: turn-based, websocket); trusted server-owned connections via `getServerWebSocketConfig({ intent })` with conversation and transcription intents and normalized completion usage (use the same intent for connection setup and event serialization; OpenAI Live retains its conversation-only server connection API and duration snapshots); for Live, `await liveModel.getServerWebSocketConfig()` because connection settings resolve asynchronously when using an asynchronous API key supplier; `api: 'live' | 'realtime'` overrides model-ID selection; Realtime tokens via `openai.experimental_realtime.getToken({ model })`; Live does not use client-secret minting (calling `getToken` for Live rejects) and authenticates on a trusted server (browser WSS through an application-owned relay, or WebRTC SDP exchange via `liveModel.doCreateWebRTCSession`). Live options via `sessionConfig.providerOptions.openai` (`Experimental_OpenAIRealtimeModelLiveOptions`: `delegation`, `input`, `speechEagerness` (`'low' | 'medium' | 'high'`, OpenAI default `'medium'`), `voice`, `store`, `client.dataChannel`). `session-usage` may carry `active_seconds` / `paused_seconds` only on the event's `raw` usage.
- Embeddings: `openai.embedding('text-embedding-3-large')` (3072 default dimensions), `text-embedding-3-small` (1536), `text-embedding-ada-002` (1536, no custom dimensions).
- Images: `openai.image('gpt-image-2.5-sunburst')` (also `gpt-image-2.6-flare` and `gpt-image-2.6-sunburst`, which add `complexity` (`'low' \| 'medium' \| 'high'`, API default `high`), `outputFormat: 'gif'` for generation with `frameCount` (2-64, API default 9) and `frameDurationMs` (20-2000, API default 200), and `markup` for editing: a transparent PNG (HTTPS URL or base64 data URL) overlaid on the first input image; supported by `gpt-image-2.5-*` and `gpt-image-2.6-*`, cannot be combined with `mask`); GPT Image models accept `moderation` (`auto` default, `low` less restrictive) on edits as well as generations; all image options also accept `safetyIdentifier` (max 128 characters); editing with `prompt: { text, images, mask }`; `gpt-image-*` models accept up to 16 input images (png / webp / jpg under 50MB). Metadata under `providerMetadata.openai.images`. Option types: `OpenAIImageModelGenerationOptions`, `OpenAIImageModelEditOptions`.
- Transcription: `gpt-4o-transcribe`, `whisper-1` (defaults to `verbose_json`), `gpt-4o-transcribe-diarize` (defaults to `diarized_json`), `gpt-transcribe` (transcription and streaming; use `languages` and `keywords`, sent for REST as repeated `languages[]` and `keywords[]` multipart fields; use `languages` instead of `language`, not both; streaming supports `keywords` with `gpt-live-transcribe` and `gpt-transcribe`, and `prompt` with `gpt-live-transcribe`, `gpt-transcribe`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` and `whisper-1`), `gpt-live-transcribe` (streaming only; `language` is sent as a single-entry `languages` list), `gpt-realtime-whisper` (streaming only). The shared `timestampGranularities: ['word', 'segment']` setting of `transcribe` works with `verbose_json` models such as Whisper; `providerOptions.openai.timestampGranularities` takes precedence, and if neither is set `verbose_json` defaults to segment timings. `timestamp_granularities` is sent only for `verbose_json`; `diarized_json` provides segment timings but no word timings; if the response has words but no segments, `segments` also contains those words.
- Speech translation: `openai.speechTranslation('gpt-realtime-translate')` (streaming only, renamed from `openai.translation`; the deprecated alias still exists in the package) with `streamSpeechTranslation`; source language is auto-detected; 24kHz 16-bit PCM in and out.
- Speech: `openai.speech('gpt-4o-mini-tts')` with voices `alloy`, `ash`, `coral`, `echo`, `fable`, `onyx`, `nova`, `sage`, `shimmer`.
- Decision models (experimental): `openai.decisionModel('gpt-6-luna')` with `experimental_decide` (Choice, Score, Boolean questions); `OpenAIDecisionModelOptions` supports `safetyIdentifier` (up to 128 characters) and `promptCacheKey` (partitions prompt cache reuse across requests sharing `state`); JSON state parts holding an object or an array of objects are sent as native `input_json` parts when they fit its limits (32 container levels, 10,000 values, 256 KiB of compact UTF-8 JSON); refusals throw `InvalidResponseDataError`.
- Extraction models (experimental): `openai.extractionModel('gpt-6.1-sol')` with `experimental_extract`; wraps an OpenAI language model and uses the Responses API's structured output to extract typed fields in one call. It returns `null` when the state has no value for a field and does not return `pNull`, `confidence`, `guess` or `source`; image and PDF files are passed to the language model, which must support them; it requests `reasoning: 'none'` by default (models without `'none'` use their lowest reasoning effort and return a compatibility warning) and forwards `providerOptions.openai`.

```ts
import { openai } from '@ai-sdk/openai';
import { experimental_extract } from 'ai';

const { answers } = await experimental_extract({
  model: openai.extractionModel('gpt-6.1-sol'),
  referenceDate: '2026-11-11',
  state: 'Invoice INV-2041. Total due $1,250.00 by March 3.',
  fields: {
    invoiceNumber: { type: 'text', instructions: 'The invoice number' },
    total: { type: 'number', instructions: 'Total due', decimals: 2 },
    dueDate: { type: 'date', instructions: 'Payment due date' },
  },
});
```

## Notes

- Since AI SDK 5 the Responses API is called by default (unless `openai.chat` is used).
- GPT-6 and later models do not support `temperature`, `topP`, `logprobs`, or the legacy `promptCacheRetention`; the provider removes them and returns a warning. Use the Responses API for GPT-6 tool calling.
- OpenAI structured outputs have limitations (for example optional schema properties are not supported); change Zod `.nullish()` / `.optional()` to `.nullable()`.
- When `requireApproval` is not set on `openai.tools.mcp`, tool calls are approved by default; connect only to trusted MCP servers. This built-in provider-defined MCP tool differs from the general MCP client (`createMCPClient`).
- Computer use and shell tools: run in an isolated environment and sandbox command execution (warnings on the official page). Treat generated programs and tool arguments of programmatic tool calling as untrusted.
- Some tools cannot be allow-listed through `allowedTools`: the tool search tool, tools marked `deferLoading` or `omitFromRequestTools`, and tools grouped into a namespace.
- Reasoning models with `openai.chat`: `maxOutputTokens` is mapped to `max_completion_tokens`; system messages are converted to developer messages when supported.
- Predicted outputs (`prediction`) are for `gpt-4o` / `gpt-4o-mini`, without tool calling support. `gpt-4o-audio-preview` accepts audio input (preview).
- `UIMessage` does not support `providerOptions`; use `convertToModelMessages` first when you need file-part `providerOptions` such as `imageDetail`.
- Reasoning effort support: GPT-5.6, GPT-6 Sol, GPT-6 Luna and GPT-6.1 Terra support `'none'`, `'low'`, `'medium'`, `'high'`, `'xhigh'` and `'max'`; GPT-6 Astra, GPT-6.1 Sol, GPT-6.2 Astra and GPT-6.2 Sol do not support `'none'`. Temperature and top P are conditional (only when reasoning effort is none) for the GPT-5.1+ / GPT-6 Luna / Sol / Terra / GPT-5.6 families and unsupported for GPT-6 Astra, GPT-6.1 Sol and `gpt-5` / `gpt-5-mini` / `gpt-5-nano` / `gpt-5-pro` / `gpt-5-codex` (per the official request capabilities table; this differs from the older prose above for the GPT-6 Luna / Sol models, where the official text was left as written).
- Structured-output refusals: the Responses API can answer with a `refusal` content part; the provider surfaces the explanation as text and reports a `content-filter` finish reason in `generateText` and `streamText` (`tool-calls` when the response also contains a client-side function call, so the tools still run). With structured output (`Output.object`), a refusal means no object can be generated and `generateText` throws `NoObjectGeneratedError` with the refusal text on `error.text` and `error.finishReason` of `'content-filter'`. Without structured output a plain-text decline arrives as ordinary text with a `stop` finish reason. The same applies to `openai.chat`; with logprobs requested, `providerMetadata.openai.logprobs` holds the content logprobs followed by the refusal logprobs.
- With non-streaming JSON output from `generateText`, when a response contains messages marked `phase: 'final_answer'`, only the last such message is parsed into `result.output` (`text`, `content`, response messages and usage still include the complete response).
- Chat Completions message names: set `providerOptions.openai.name` on a system, developer, user or assistant message (not on content parts or call-level options); non-string values are rejected, tool messages do not support names (omitted with an `unsupported` warning), and the default Responses model does not support them. Use pseudonyms rather than personal identifiers.
- Realtime, decision models and batch are experimental and may change in patch releases.
- Model IDs and capability tables are copied as written in the source (not exhaustive; any provider model ID string is accepted). Package version at the pinned tag: `@ai-sdk/openai` 4.0.144.
- Speech `instructions` are supported by `gpt-4o-mini-tts` only; the official capability table now marks `tts-1` and `tts-1-hd` as not supporting `instructions`.
- The AI SDK uses AI Gateway by default for model strings (`AI_GATEWAY_API_KEY`); AI Gateway does not expose every API in `@ai-sdk/openai`, so use the direct provider for provider-specific APIs or custom connection settings. Gateway feature and provider-option support depends on the model and the provider serving the request.
- Preserved reasoning: to check whether reasoning was dropped, read `providerMetadata.openai.inputTransformations` (each removed reasoning item is listed with its `id` and a `reason` such as `prefix_mismatch`, `model_mismatch` or `end_user_mismatch`; an empty array when nothing was removed; for streams await `result.providerMetadata` after consuming the stream).

```ts
const result = await generateText({
  model: openai.responses('gpt-6.2-astra'),
  messages,
});

console.log(result.providerMetadata?.openai?.inputTransformations);
// [{ id: 'rs_...', type: 'reasoning', action: 'removed', reason: 'prefix_mismatch' }]
```

- `additionalTools` entries only select a tool registered in `tools`: the provider sends the definition derived from that tool (function and namespace entries use its description, input schema, `strict` setting and `deferLoading` option; custom entries use its `description` and `format`), and the `description`, `parameters`, `strict`, `defer_loading` and `format` inside an entry are not sent. Entries for unregistered tools are dropped with a warning; a namespace entry loads only the registered tools it lists; an entry may name a tool already in the request tools (its definition is sent again at the named position); tools that set `allowedCallers` cannot be loaded from history (dropped with a warning); when the request sets `allowedTools`, history can only load tools in that set and namespace entries are not loaded. Register every tool you load this way, usually with `omitFromRequestTools: true`, and give it a `description`. `omitFromRequestTools` only affects serialization: decide which tools a user may run with `activeTools` or by choosing which tools to register on the server.
- Model lookup: `openaiModelCapabilities(modelId)` (exported from `@ai-sdk/openai`) returns a model's capabilities and provider options by endpoint without an API call (`undefined` for unknown IDs); e.g. `openaiModelCapabilities('gpt-5.6')?.endpoints.responses`.
- Capability tables (ai@7.1.4): `gpt-6.2-astra` and `gpt-6.2-sol` are added (Image Input, Object Generation, Tool Usage; reasoning efforts `low`, `medium`, `high`, `xhigh`, `max`; temperature and top P not supported). The request-capabilities table now lists the efforts for models previously "Not declared" (`gpt-5.4-pro` `medium`/`high`/`xhigh` with temperature and top P not supported; `gpt-5.3-chat-latest`, `gpt-5.2-chat-latest`, `gpt-5.1-chat-latest` `medium`; `gpt-5.2-pro` `medium`/`high`/`xhigh`; `gpt-5.1-codex` and `gpt-5.1-codex-mini` `none`/`low`/`medium`/`high`; `gpt-5-pro` `high`; `gpt-5-codex` `low`/`medium`/`high`); "Not declared" now means the model does not reason. GPT-5 Pro, GPT-5.2 Pro and GPT-5.4 Pro use the Responses API; GPT-5 Pro and GPT-5.4 Pro do not support flex processing. For GPT-5.1, GPT-5.2, GPT-5.4 (including mini/nano), GPT-5.5 and GPT-5.6 models logprobs require reasoning effort `'none'`; GPT-5, GPT-5 mini/nano, GPT-5 Pro, GPT-5.2 Pro and GPT-5.4 Pro do not support logprobs (removed with a warning). `gpt-image-2` now lists "Standard presets and custom dimensions". Transcription table: `whisper-1`, `gpt-4o-mini-transcribe` and `gpt-4o-transcribe` now show Streaming supported, and `gpt-transcribe` shows Duration supported.
- Capability tables (ai@7.1.19): a Video Input column is added; `gpt-6.3-astra` is added with Image Input, Object Generation and Tool Usage, Audio and Video Input conditional (Responses API only), reasoning efforts `low`, `medium`, `high`, `xhigh`, `max`, temperature and top P not supported. Image models: only `gpt-image-2.6-flare` / `-sunburst` list `gif` and `svg` generation formats and complexity; `dall-e-*` list `png` only.
- Source inconsistency: the official transcription prose still says `languages` and `keywords` apply to REST transcription only and warn with `streamTranscription`, while the option list on the same page says streaming supports `keywords` with `gpt-live-transcribe` and `gpt-transcribe`. This page follows the option list for `keywords`; `languages` is REST only.
- Source inconsistency: the official page says `'ultrafast'` is available on `gpt-6-astra`, `gpt-6.1-sol`, `gpt-6.2-astra` and `gpt-6.2-sol` and not on `gpt-5.6-sol`, while the JSDoc of the chat options in `@ai-sdk/openai` 4.0.144 (`openai-chat-language-model-options.ts`) still reads "Only available for gpt-5.6-sol"; the model catalog in the same package marks `ultrafast` unsupported for the earlier models (`withoutUltrafast`). This page follows the official page.
- Prompt caching with stored messages: if cached tokens drop after loading history from a database, see https://ai-sdk.dev/docs/troubleshooting/prompt-cache-misses-with-stored-messages.
- Adapted from the official docs: the client video example uses `isStepCount` (v7 name) instead of the official `stepCountIs`, which is a deprecated alias.
- Source: https://ai-sdk.dev/providers/ai-sdk-providers/openai (ai@7.1.19, retrieved 2026-12-24)
- This is the AI SDK provider package; the raw OpenAI APIs are covered by openai-api-core, openai-realtime-audio and openai-images-video.

## Related

- [OpenAI Compatible Providers](./openai-compatible-providers.md)
- [AI SDK Providers](./ai-sdk-providers.md)
- [AI Gateway](./ai-gateway.md)
- [Provider & Model Management](./provider-management.md)
