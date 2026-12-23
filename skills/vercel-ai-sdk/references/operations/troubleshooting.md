---
source: https://ai-sdk.dev/docs/troubleshooting
---

# Troubleshooting (aggregated)

Common issues with the AI SDK, aggregated from the official troubleshooting section (31 pages) into Issue / Cause (or Background) / Solution tables. Each row corresponds to `https://ai-sdk.dev/docs/troubleshooting/<slug>`; the slug is given in the first column.

## Signature / Usage

Most representative fix: `streamText` reports errors as stream parts instead of throwing, so log them with `onError`:

```tsx
import { streamText } from 'ai';

const result = streamText({
  model,
  prompt: 'Invent a new holiday and describe its traditions.',
  onError({ error }) {
    console.error(error); // your error logging logic here
  },
});
```

## Options / Props

### Streaming and deployment

| Slug / Issue | Cause / Background | Solution |
| --- | --- | --- |
| `stream-text-not-working`: `streamText` does not work, throws no errors, and the stream only contains error parts | `streamText` immediately starts streaming; errors become part of the stream and are not thrown, to prevent e.g. servers from crashing | Provide an `onError` callback (see snippet above) |
| `streaming-not-working-when-deployed`: streaming works locally but a deployed app returns only the full response after a while | Varied, depends on the deployment environment | Add `'Transfer-Encoding': 'chunked'` and/or `Connection: 'keep-alive'` headers to `createUIMessageStreamResponse({ stream: toUIMessageStream({ stream: result.stream }), headers: {...} })` |
| `streaming-not-working-when-proxied`: streaming does not work locally or in some proxy environments; only the full response is returned | Proxy middleware; if configured to compress the response, streaming fails | Add the `'Content-Encoding': 'none'` header to the streaming response (only affects the streaming API) |
| `timeout-on-vercel`: longer responses are chopped off, Vercel timeouts, or `Uncaught (in promise) Error: Connection closed` | (none stated) With Vercel Fluid Compute the default function duration is 5 minutes (300 seconds) across all plans | Raise `maxDuration`: Next.js `export const maxDuration = 600;`; other frameworks `vercel.json` `functions.<path>.maxDuration`. Above 300 seconds requires a Pro or Enterprise plan. Limits stated: Hobby up to 300 s, Pro up to 800 s, Enterprise up to 800 s |
| `azure-stream-slow`: OpenAI on Azure streams slowly and in big chunks | A Microsoft Azure issue; reported fix: in Azure AI Studio, "Shared resources" > "Content filters", create a content filter and set "Streaming mode (Preview)" under "Output filter" from "Default" to "Asynchronous Filter" | Use `smoothStream()` to stream each word individually: `streamText({ model, prompt, experimental_transform: smoothStream() })` |
| `strange-stream-output`: `useChat` / `useCompletion` stream output shows `0: "Je"` ... instead of text (SDK `3.0.20` or newer, custom client code with `StreamingTextResponse`) | The SDK switched to the stream data protocol in `3.0.20`; you see the raw stream data protocol response | Send a raw text stream with `createTextStreamResponse({ stream: toTextStream({ stream: result.stream }) })`, or pin the SDK to `3.0.19` |
| `use-chat-failed-to-parse-stream`: `"Failed to parse stream string. Invalid code"` (SDK `3.0.20` or newer) | `useChat` / `useCompletion` expect stream data protocol parts; caused by an older SDK in the backend, a text stream from a custom provider, or a raw LangChain stream result | Switch to raw text stream processing: `useChat({ streamProtocol: 'text' })` |
| `use-chat-an-error-occurred`: `useChat` shows "An error occurred" | Error messages from `streamText` are masked by default when using `toUIMessageStream` (secure-by-default) | Pass an `onError` function to `toUIMessageStream` (or to `createUIMessageStream`); log the full error on the server inside it and return only a fixed, safe message for allowed error kinds, e.g. `error instanceof APICallError ? 'The model provider returned an error.' : 'An unexpected error occurred.'`. The official example returns `error.message` / `JSON.stringify(error)` unchanged, which may expose provider request and response details, so use that only in local development (e.g. behind `process.env.NODE_ENV === 'development'`). Failed tool calls are not masked by default: their error text reaches the client as the model received it, unless you set `redactToolErrors` or pass your own `onError`. A custom `onError` also handles failed tool calls unless `redactToolErrors` is `false`; the official example now returns `error.toString()` to match the error text the model receives, and if the two texts differ the stored messages no longer match what the model received (see the tool usage guide sections Errors and Tool error text and message history) |
| `streaming-status-delay`: `useChat` status is `"streaming"` immediately but no text appears for seconds | The status changes to `"streaming"` as soon as the connection is established, including metadata streaming | Custom loading state: `status === 'streaming' && lastMessage?.role === 'assistant' && lastMessage?.parts?.length === 0` (or check for a specific part type) |
| `react-maximum-update-depth-exceeded`: React error `Maximum update depth exceeded` while AI responses stream in | By default the UI re-renders on every chunk; this can overload rendering | Use the `throttle` option: `useChat({ throttle: 50 })` / `useCompletion({ throttle: 50 })` |
| `unclosed-streams`: the streamable UI is slow to update | A streamable UI created with `createStreamableUI` was not closed | Call `.done()` on the stream (`stream.done('4')`) |
| `stream-abort-handling`: `onEnd` is not called when the stream is aborted with `toUIMessageStream` | The abort handler immediately terminates the response, so `onEnd` has no chance to run | Add `consumeSseStream: consumeStream` to `createUIMessageStreamResponse` |
| `abort-breaks-resumable-streams`: with `useChat({ resume: true })`, client aborts (closing a tab, refreshing, navigating away, `stop()`) are treated as disconnects and request-signal forwarding can cancel work that resumption expects to keep running | Stream resumption needs the server to keep the stream producer running even when no client is connected; explicit cancellation needs a separate server-side signal | Use `resume: true` for reconnecting and add a dedicated stop endpoint (load chat and active stream ID, persist the latest partial assistant message, cancel the producing work, clear the active stream reference only if it still points to the same stream); on the client POST to your stop endpoint (e.g. `/api/chat/<chatId>/stop`) before calling `chat.stop()`. Do not call the stop endpoint from route cleanup, page unload, or unmount. Without resumption, set `resume: false` and use `stop()` |

### useChat and messages

| Slug / Issue | Cause / Background | Solution |
| --- | --- | --- |
| `use-chat-tools-no-response`: server logs show the tool call and tool result but the model does not respond | Incoming UI messages must be model messages | Convert with `messages: await convertToModelMessages(messages)` |
| `use-chat-custom-request-options`: custom `headers`, `body`, `credentials` set on `useChat` are not sent | `useChat` no longer supports `headers` / `body` / `credentials` directly on the hook | Request-level: `sendMessage({ text }, { headers, body })` (recommended for dynamic values); static: `new DefaultChatTransport({ api, headers, body, credentials })`; dynamic at hook level: resolvable functions on the transport (`new DefaultChatTransport({ api, headers: () => ({...}), body: () => ({...}), credentials: () => ... })`). Request-level options take precedence over hook-level options. For changing component state prefer request-level, or `useRef` with `ref.current` |
| `use-chat-stale-body-data`: dynamic values passed in hook-level `body` stay at the initial render value | Hook-level body configuration is evaluated once at initial render | Pass dynamic values as the second argument of `sendMessage(..., { body: { temperature, userId } })`; or use `transport: new DefaultChatTransport({ api, body: () => ({ temperature: temperatureRef.current }) })` with a ref. Server: destructure custom fields from `req.json()` |
| `repeated-assistant-messages`: assistant messages appear duplicated in the UI (tool calls or complex flows) | UI message streams generate new message IDs for each new message | Pass `originalMessages: messages` (and `generateMessageId`) to `toUIMessageStream` so existing IDs are reused |
| `ontoolcall-type-narrowing`: TypeScript error passing `toolCall.toolName` to `addToolOutput` inside `onToolCall` | Static tools have literal name types; dynamic tools have `toolName: string`, so TypeScript cannot narrow | Check `if (toolCall.dynamic) { return; }` first, then call `addToolOutput({ tool: toolCall.toolName, toolCallId, output })`. The deprecated `addToolResult` is handled the same way |
| `tool-invocation-missing-result`: error "ToolInvocation must have a result" when a tool without `execute` is called | A tool without `execute` whose result is not provided through other means (`useChat` `onToolCall` / `addToolOutput`); every tool call must have a result before the conversation can continue | Server-side: define `execute`. Client-side: omit `execute` and call `addToolOutput({ tool, toolCallId, output })` (with `sendAutomaticallyWhen: lastAssistantMessageIsCompleteWithToolCalls`); do not await `addToolOutput` inside `onToolCall` to avoid deadlocks; use `state: 'output-error'` with `errorText` for failures |
| `missing-tool-results-error` (`AI_MissingToolResultsError`): "Tool results are missing for tool calls: ..." | A new message is sent while tool calls from a previous turn are unresolved. Core validation requires each `tool-call` to be resolved by a `tool-result` or, with tool approvals, a `tool-approval-response` | Add a `role: 'tool'` message containing the `tool-result` (or the `tool-approval-response` with `approvalId` and `approved`) before the next user message |
| `tool-calling-with-structured-outputs`: combining tool calling with structured output generation | With `output`, structured output generation counts as an additional step | Adjust `stopWhen` to at least your intended step count + 1, e.g. `stopWhen: isStepCount(3)` for tool call + tool result + structured output |
| `no-object-generated-content-filter`: `NoObjectGeneratedError` with finish reason `content-filter` using OpenAI structured outputs | OpenAI structured outputs require specific JSON Schema; Zod `.nullish()` and `.optional()` produce incompatible schemas (`.nullable()` is compatible) | Replace `.nullish()` / `.optional()` with `.nullable()` in the `Output.object` schema |
| `high-memory-usage-with-images`: memory grows when processing many images with `generateText` / `streamText` (especially `experimental_download` or base64 images) | With `include`, the SDK includes full request messages and request / response bodies in step results; base64 image data can be 1 MB+ per image and accumulates when results are retained | Control `include`: `requestBody`, `requestMessages` (both `generateText` and `streamText`), `rawChunks` (`streamText` only), `responseBody` (`generateText` only); all default `false`. Store only the data you need (e.g. `result.text`) |

### Prompt caching with stored messages

`prompt-cache-misses-with-stored-messages`: the conversation history is loaded from a database that does not keep the key order of JSON objects, and the first request of the next turn reads fewer tokens from the cache than expected when the previous turn had tool calls (visible in `usage.inputTokenDetails.cacheReadTokens`; no error is thrown).

- Cause: providers such as OpenAI and Anthropic only read from the prompt cache when the start of a request is identical to an earlier request, and tool call inputs and JSON tool results are objects. Postgres `jsonb` "does not preserve the order of object keys" ([PostgreSQL documentation](https://www.postgresql.org/docs/current/datatype-json.html)); a DynamoDB map is "an unordered collection of name-value pairs" ([DynamoDB documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html#HowItWorks.DataTypes.Document.Map)). After a round trip through such a store, a tool call or tool result can come back with its keys in another order, so the request text changes (for example `"arguments":"{\"query\":\"stackable mugs\",\"limit\":2}"` in turn 1 versus `"arguments":"{\"limit\":2,\"query\":\"stackable mugs\"}"` in turn 2 of an OpenAI Responses API request).
- Solution 1 (preferred): store messages in a type that keeps the key order, so the model sees tool calls and results in their original key order. In Postgres, use `json` or `text` instead of `jsonb`; in DynamoDB, store the serialized message as a string instead of a map. You can still index and query a `json` column in Postgres through an expression index on `body::jsonb`; use the cast in the filter and read the original `body` column when loading the conversation (casting an existing `jsonb` value back to `json` cannot recover the original key order):

```sql
CREATE INDEX messages_body_idx ON messages USING gin ((body::jsonb));

SELECT body FROM messages WHERE body::jsonb @> '{"role":"tool"}';
```

- Solution 2: if you cannot change how you store messages, sort keys in a language model middleware, applied on every request (including the first time a tool call or result is sent back to the model). Read the tradeoffs below before sorting tool call inputs:

```ts
import type { LanguageModelMiddleware } from 'ai';

function sortKeys<T>(value: T): T {
  if (Array.isArray(value)) {
    return value.map(sortKeys) as T;
  }

  if (value === null || typeof value !== 'object') {
    return value;
  }

  return Object.fromEntries(
    Object.keys(value)
      .sort()
      .map(key => [key, sortKeys((value as Record<string, unknown>)[key])]),
  ) as T;
}

export function sortToolJsonKeysMiddleware(): LanguageModelMiddleware {
  return {
    specificationVersion: 'v4',
    transformParams: async ({ params }) => ({
      ...params,
      prompt: params.prompt.map(message => {
        if (message.role === 'assistant') {
          return {
            ...message,
            content: message.content.map(part =>
              part.type === 'tool-call' && typeof part.input === 'object'
                ? { ...part, input: sortKeys(part.input) }
                : part,
            ),
          };
        }

        if (message.role === 'tool') {
          return {
            ...message,
            content: message.content.map(part =>
              part.type === 'tool-result' &&
              (part.output.type === 'json' || part.output.type === 'error-json')
                ? {
                    ...part,
                    output: {
                      ...part.output,
                      value: sortKeys(part.output.value),
                    },
                  }
                : part,
            ),
          };
        }

        return message;
      }),
    }),
  };
}
```

Wrap your model with the middleware:

```ts
import { openai } from '@ai-sdk/openai';
import { wrapLanguageModel } from 'ai';
import { sortToolJsonKeysMiddleware } from './sort-tool-json-keys-middleware';

const model = wrapLanguageModel({
  model: openai('gpt-6-luna'),
  middleware: sortToolJsonKeysMiddleware(),
});
```

Sorting tool call inputs can change the answers you get: models can copy the order of earlier calls and [write a `result` before working through the `steps`](https://github.com/vercel/ai/issues/25698#issuecomment-7360200729), and even with `strict: true` [an Anthropic user reported incorrect field values](https://github.com/vercel/ai/issues/25698#issuecomment-7426888762) when the key order in the history differed from the schema. Sorting inputs can also reduce cache hits between steps of the same turn, because [OpenAI can cache a tool call as the model generates it](https://github.com/vercel/ai/issues/25698#issuecomment-7355683577) and cannot reuse those tokens if the arguments are sent back in a different order. The example sorts both tool call inputs and JSON tool results; if you already preserve the order of tool call inputs, omit the `message.role === 'assistant'` block to sort only the results (sorting results alone cannot prevent a cache miss if the input keys also change order). If you add the middleware to a conversation in progress, the first request can miss the cache where the key order changes.

Finding where the prompt changes: compare the last request of one turn with the first request of the next turn. The `include` option keeps the request body of each step in the result:

```ts
import { generateText, stepCountIs } from 'ai';

const result = await generateText({
  model,
  tools,
  messages,
  stopWhen: stepCountIs(5),
  include: { requestBody: true },
});

// the first and the last request that this turn sent to the provider
const firstRequestBody = result.steps[0]?.request.body;
const lastRequestBody = result.steps.at(-1)?.request.body;
```

Keep `lastRequestBody` until the next turn, and compare it with the `firstRequestBody` of that turn:

```ts
// Returns the text around the first character where two request bodies differ.
function firstDifference(previous: unknown, next: unknown) {
  const a = JSON.stringify(previous) ?? '';
  const b = JSON.stringify(next) ?? '';

  let index = 0;
  while (index < a.length && a[index] === b[index]) {
    index++;
  }

  return {
    previous: a.slice(Math.max(0, index - 40), index + 60),
    next: b.slice(Math.max(0, index - 40), index + 60),
  };
}

console.log(firstDifference(lastRequestBodyOfPreviousTurn, firstRequestBody));
```

When the history is intact, the two request bodies first differ where the new messages of the turn begin. When the key order has changed, they first differ inside a tool call or tool result of the previous turn. This behavior and the tradeoffs of sorting keys are discussed in [GitHub issue #25698](https://github.com/vercel/ai/issues/25698), which includes a runnable reproduction.

### TypeScript and tooling

| Slug / Issue | Cause / Background | Solution |
| --- | --- | --- |
| `model-is-not-assignable-to-type`: `Type 'SomeModel' is not assignable to type 'LanguageModelV1'` after updating the SDK (similar errors can occur with `EmbeddingModelV4`) | New features are added to the model specification, causing incompatibility with older provider versions | Update provider packages and the AI SDK to the latest version |
| `unsupported-model-version` (`AI_UnsupportedModelVersionError`): `Unsupported model version v1 for provider "ollama.chat"...` when migrating to AI SDK 5 | The provider package implements the older v1 specification; AI SDK 5 only supports specification version `v2` | Update `@ai-sdk/*` providers to `2.0.0` or later; for AI SDK 5: `ai` `5.0.0`+, `@ai-sdk/provider` `2.0.0`+, `zod` `4.1.8`+. Verify third-party / custom providers (peer dependency `@ai-sdk/provider` `2.0.0`+). `pnpm install ai@^5 @ai-sdk/openai@^2 @ai-sdk/anthropic@^2` for AI SDK 5 |
| `typescript-performance-zod`: TypeScript server crashes or hangs, very slow type checking, "Type instantiation is excessively deep and possibly infinite" (AI SDK 5 with Zod) | With the standard `import { z } from 'zod'`, different module resolution settings caused TypeScript to load the same Zod declarations twice, leading to expensive structural comparisons | Upgrade to Zod `4.1.8` or later (`pnpm add zod@^4.1.8`), or set `"moduleResolution": "nodenext"` in `tsconfig.json` |
| `typescript-cannot-find-namespace-jsx`: `error TS2503: Cannot find namespace 'JSX'` in a project without React (e.g. a Hono server) | The AI SDK depends on `@types/react`, which defines the `JSX` namespace; to be removed in the next major version | `npm install @types/react` |
| `jest-cannot-find-module-ai-rsc`: `Cannot find module '@ai-sdk/rsc'` in Jest tests for RSC components | Jest module resolution | Add `"moduleNameMapper": { "^@ai-sdk/rsc$": "<rootDir>/node_modules/@ai-sdk/rsc/dist" }` to `jest.config.js` |

### RSC and Server Actions

| Slug / Issue | Cause / Background | Solution |
| --- | --- | --- |
| `server-actions-in-client-components`: inline `"use server"` Server Actions are not allowed in Client Components | Next.js restriction | Export them from a separate file with `"use server"` at the top, pass them down via props from a Server Component, or use `createAI` + `useActions` |
| `client-stream-error` ("Only plain objects can be passed from client components"): error when using `streamText` with Server Actions | `streamText` returns an object with methods or complex structures that cannot be serialized to the client | Return only serializable data; use `createStreamableValue` to pass streamed values to the client |
| `streamable-ui-errors`: `Variable Not Found`, `Cannot find div`, "`Component` refers to a value, but is being used as a type" | Streamable UI in server actions in a file ending in `.ts` instead of `.tsx` | Rename the file to `.tsx` |

## Notes

- Source: https://ai-sdk.dev/docs/troubleshooting/prompt-cache-misses-with-stored-messages (new in 7.1.4; ai@7.1.19, retrieved 2026-12-24) and https://ai-sdk.dev/docs/troubleshooting/missing-tool-results-error (ai@7.1.4, retrieved 2026-12-10).
- `prompt-cache-misses-with-stored-messages` (7.1.4): the code is copied verbatim from the official page, including `stepCountIs` (the stop-condition helper used elsewhere in this skill is `isStepCount`; `ai` 7.1.4 still exports both names). `specificationVersion: 'v4'` and the `include.requestBody` option match the `ai` 7.1.4 `.d.ts`; the model ID `gpt-6-luna` is transcribed as published.
- `missing-tool-results-error` (7.1.4): the official examples now use `input` on the `tool-call` part and `output: { type: 'text', value: ... }` on the `tool-result` part (previously `args` / `result`); the row text above is unchanged because it carries no code.
- Several rows reference removed or older APIs (for example the stream data protocol of SDK `3.0.20`, `LanguageModelV1`, `StreamingTextResponse`, `unsupported-model-version` for AI SDK 5); they are kept because the official page remains in the 7.1.4 documentation.
- Code in the originals uses placeholder `__MODEL__` / `__PROVIDER_IMPORT__`; snippets here use `model` as a stand-in.
- The `use-chat-an-error-occurred` row departs from the official example for security reasons: the official page forwards `error.message` / `JSON.stringify(error)` as is, but the default masking exists to prevent leaking sensitive information.
- AI SDK RSC (`@ai-sdk/rsc`) rows apply to an experimental package.
- Vercel platform settings referenced in the timeout row (Fluid Compute, plan limits, `vercel.json`) are covered by the vercel skill; plan limits quoted here are as stated on the AI SDK page.

- The official `unsupported-model-version` row installs with `@latest`; this skill's latest is v7, so the AI SDK 5 command here pins the target major (`ai@^5`, `@ai-sdk/*@^2`).

## Related

- [Error Handling](./error-handling.md)
- [AI SDK Errors](./errors.md)
- [Stopping Streams](./stopping-streams.md)
- [Vercel Deployment Guide](./vercel-deployment-guide.md)
