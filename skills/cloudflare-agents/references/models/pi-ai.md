---
source: https://developers.cloudflare.com/agents/models/pi-ai/
---

# Pi AI provider (agents/models/pi-ai)

`createAI` from `agents/models/pi-ai` has the same factory and options as the AI SDK provider but returns Pi AI `Model` objects, for use with Pi AI's `stream` / `complete`, Pi Durable, the Pi harness, or any framework built on a Pi AI `Models` registry.

## Signature / Usage

Needs `@earendil-works/pi-ai@~1.11.0` (optional peer dependency of `agents`): `npm i agents @earendil-works/pi-ai`. Add the `AI` binding to Wrangler, or pass `accountId` and `apiToken`.

```ts
import { createAI } from "agents/models/pi-ai";

export default {
	async fetch(request: Request, env: Env) {
		const ai = createAI({ binding: env.AI });

		const reply = await ai.complete(
			ai("@cf/deepseek-ai/deepseek-v4.1-flash-1214"),
			{
				messages: [{ role: "user", content: "Hello", timestamp: Date.now() }],
			},
		);

		// `content` holds text, thinking, and tool call parts.
		const text = reply.content
			.filter((part) => part.type === "text")
			.map((part) => part.text)
			.join("");

		return Response.json({ text });
	},
};
```

Four ways to name a model:

```ts
import { createAI } from "agents/models/pi-ai";
import { getBuiltinModel } from "@earendil-works/pi-ai/providers/all";

const ai = createAI({ binding: env.AI, id: "my-gateway" });

// 1. A Workers AI model, by its @cf/ id.
ai("@cf/deepseek-ai/deepseek-v4.1-flash-1214");

// 2. An AI Gateway dynamic route, by dynamic/<route>.
ai("dynamic/support");

// 3. A model from the AI Gateway catalog, by <provider>/<id>.
ai("anthropic/claude-opus-5.5");
ai("openai/gpt-6.3-astra");
ai("google/gemini-4-neon"); // From Agents SDK v0.35.1.

// 4. Any Pi AI model object, from any Pi AI registry.
ai(getBuiltinModel("anthropic", "claude-opus-5-6"));
```

Claude Opus 5.6 and Claude Sonnet 5.6 are in Pi AI 1.11's Anthropic registry but not in its AI Gateway catalog, so `ai("anthropic/claude-opus-5.6")` throws. Pass the model object, with Anthropic's spelling of the id:

```ts
ai(getBuiltinModel("anthropic", "claude-opus-5-6"));
ai(getBuiltinModel("anthropic", "claude-sonnet-5-6"));
```

A Pi session on the `cloudflare` provider cannot use a model object, whether for Claude 5.6 or for an unlisted id.

Streaming and the Pi harness:

```ts
const model = ai("anthropic/claude-opus-5.5");
const context = {
	messages: [{ role: "user", content: "Hi", timestamp: Date.now() }],
};

for await (const event of ai.stream(model, context)) {
	// text_delta, thinking_delta, toolcall_*, done, error
}

await ai.completeSimple(model, context, { reasoning: "low" });
```

```ts
import { createModels } from "@earendil-works/pi-ai/models";
import { createAI } from "agents/models/pi-ai";

const ai = createAI({ binding: env.AI });
const models = createModels();
models.setProvider(ai.provider);

// In PiHarness options:
// defaults: { model: ai("@cf/deepseek-ai/deepseek-v4.1-flash-1214") }

// For one session:
await session.setModel(ai("anthropic/claude-opus-5.5"));
```

Options, fallback, metadata, and images:

```ts
const ai = createAI({ binding: env.AI, id: "prod", cacheTtl: 60 });

const model = ai("anthropic/claude-opus-5.5", {
	cacheTtl: 3600,
	cacheKey: "greeting-v1",
	metadata: { team: "growth" },
	eventId: "turn-17",
	requestTimeoutMs: 30_000,
	retries: { maxAttempts: 3, backoff: "exponential", retryDelayMs: 500 },
	byokAlias: "production",
});
```

```ts
ai(getBuiltinModel("anthropic", "claude-opus-5-6"), {
	fallback: ["@cf/deepseek-ai/deepseek-v4.1-flash-1214"],
});
```

```ts
const message = await ai.complete(model, context);
const cloudflare = message.diagnostics?.find(
	(d) => d.type === "cloudflare",
)?.details;
// { model, gateway, provider?, specifier?, logId?, eventId?, cacheStatus?,
//   step?, traceId?, runId? }
```

```ts
const images = ai.images("@cf/black-forest-labs/flux-1-schnell", { steps: 8 });
const result = await ai.generateImages(images, {
	input: [{ type: "text", text: "A red bicycle" }],
});
```

## Options / Props

Same options as the AI SDK provider: `id`, `skipCache`, `cacheTtl`, `cacheKey`, `collectLog`, `metadata`, `eventId`, `requestTimeoutMs`, `retries`, `byokAlias`, `zdr`, `fallback`, `headers`, `sessionAffinity`, `reasoningEffort`, `chatTemplateKwargs` (`vendorKey` is AI SDK only).

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `ai.complete` / `ai.stream` | methods | — | Pi AI entry points; `stream` yields `AssistantMessageEvent`s. |
| `ai.completeSimple` / `ai.streamSimple` | methods | — | Take Pi AI simple options such as `reasoning` level and `maxTokens`. |
| `ai.streamFn` | function | — | `streamSimple`, bound, for frameworks taking a stream function (pi-agent-core `Agent({ streamFn })`). |
| `ai.provider` | provider | — | Register on a Pi `Models` registry with `models.setProvider(ai.provider)`. |
| `ai.images(id, opts)` / `ai.generateImages` | methods | — | Workers AI image generation. |
| `@cf/` metadata overrides | object | context window 128,000, output 8,192, cost 0 for unlisted ids | `name`, `contextWindow`, `maxTokens`, `reasoning`, `input`, `cost`, `streamIdleTimeoutMs`. |
| `onResponse` | callback | — | Receives status and headers of every response, including a vendor's error response and the gateway's own failure (for example `retry-after`); reported once per request, and reconnects of a resumed stream are not reported again. |

## Notes

- Any string other than the four forms throws `TypeError`. Catalog ids use the catalog spelling (`anthropic/claude-opus-5.5`); model objects from a vendor registry keep vendor spelling. A dynamic route runs under the gateway you created it on (set `id`).
- The `<provider>/<id>` list comes from the installed Pi AI version, so a Pi AI upgrade can drop ids. `ai()` throws a `TypeError` for a dropped id, including one in a `fallback` list. Pi AI 1.11, which Agents SDK v0.38.0 uses, no longer lists `anthropic/claude-sonnet-4.5`, `openai/gpt-4.1-nano`, `openai/gpt-5`, `openai/gpt-5-mini`, `openai/gpt-5-nano`, `openai/o3`, `openai/o3-mini`, and `openai/o4-mini`. Choose a listed id, such as `openai/gpt-5.4` or `anthropic/claude-opus-5.5`. The error message suggests `getBuiltinModel()`, but Pi AI's vendor registries dropped these models too; to keep an unlisted id, pass your own Pi AI model object.
- Continue a turn on Gemini: Gemini 3 and later models refuse a turn with a `400` error when the first function call of an earlier step has no thought signature, for example after a fallback to Gemini or a change of model in the middle of a turn. From Agents SDK v0.36.0 the provider sends Google's documented placeholder signature for those calls; nothing to configure. From v0.38.0 the provider recognizes Gemini 3 and later from Pi AI's `compat.requiresToolCallId` flag, so ids without a version number, such as `gemini-helium`, work too; if you build a model object for such an id yourself, set that flag to `true`.
- Routing by model `api`: `cloudflare-ai` (`@cf/` and dynamic) via `env.AI.run()`; `anthropic-messages` and `openai-responses` for catalog models via `env.AI.run()` in native format; `google-generative-ai` for `google/` models (from Agents SDK v0.35.1) via `env.AI.run()` to AI Gateway in Google's Generate Content format (over the REST API's `/ai/run`, as `{ model, input }`, with no stream requested, so one whole response is read as a stream of one event); other model objects via the binding's `fetch` to the provider-native endpoint (from v0.35.1 a Google model object goes to the `google-ai-studio` provider as `v1beta/models/<id>:streamGenerateContent?alt=sse`). Only `cloudflare-ai`, `anthropic-messages`, `openai-responses`, `openai-completions`, and (from v0.35.1) `google-generative-ai` route; `mistral-conversations`, `google-vertex`, `amazon-bedrock`, `azure-openai-responses`, `openai-codex` end with an `error` event naming the `api`.
- `google/` ids (from Agents SDK v0.35.1): Pi AI's gateway catalog lists no Google models, so the provider takes them from Pi AI's own Google registry (`@earendil-works/pi-ai/providers/google`) under the ids the AI Gateway catalog serves them by, without Google's `-preview` suffix (`google/gemini-3.1-pro` is Google's `gemini-3.1-pro-preview`); other Google ids such as the Gemini TTS models throw `TypeError`. The `google-generative-ai` wire builds Pi AI's Gemini thinking config: Gemini 3 and later get a `thinkingLevel` mapped through `thinkingLevelMap` (sent lowercase on `/run`), Gemini 2.5 gets a `thinkingBudget`; with no `reasoning` level on `completeSimple()` / `streamSimple()`, Gemini 2.5 gets `thinkingBudget: 0` (Gemini 2.5 Pro gets no budget, since it cannot turn thinking off) and Gemini 3 and later get the lowest declared level; `ai.complete()` / `ai.stream()` send no thinking config.
- On the `openai-completions` wire reasoning is sent only as `reasoning_effort`; other `compat.thinkingFormat` values (`deepseek`, `qwen`, `openrouter`) are dropped and recorded in a `cloudflare-compat` diagnostic. `reasoningEffort` and `chatTemplateKwargs` are dropped on third-party models.
- Sessions store only provider and id: use the `@cf/`, `dynamic/`, `<provider>/<id>` forms with the Pi harness (provider id `CLOUDFLARE_PROVIDER_ID`); options passed to `ai(model, options)` do not reach a session, so set them on `createAI`. A model object keeps its vendor provider id, unknown to the registry. Per-model options are stored under symbol keys that `JSON.stringify` / `structuredClone` drop; re-apply with `ai(model, options)` after loading.
- Transient errors (cut-off stream, silence for `streamIdleTimeoutMs`, a chat completions stream ending with `finish_reason: "error"`, or an OpenRouter stream that stops with no output for a failure reason) are retried by the Pi harness; `rawStopReason` records the provider's finish reason (for OpenRouter with the upstream reason, for example `stop.MALFORMED_RESPONSE`). Anthropic and OpenAI catalog streams and dynamic routes resume through the binding (up to five drops, run id in the `cloudflare` diagnostic's `runId`); `@cf/` streams and off-catalog model objects do not.
- With a `sessionId`, an Anthropic model whose `baseUrl` is `api.anthropic.com` uses Pi AI's message threads, which AI Gateway forwards, so later requests send only the new messages; a thread expires after a few minutes idle, and when Anthropic can no longer continue it Pi AI sends the whole conversation as a new thread. To send the whole conversation every time, set `disableContinuation: true` on the call or `compat.supportsMessageThreads: false` on the model.
- Fallback: tried in order only before any output; the answer has a `cloudflare-fallback` diagnostic and `message.model` names the answering model. Failed requests produce a `cloudflare-error` diagnostic (`status`, `code`, `logId`); gateway failures become `CloudflareAIError`.
- Account-id mode needs a token with **Workers AI Read** and **AI Gateway Run**; it is sent only to the AI Gateway REST API and `gateway.ai.cloudflare.com`. Keep it a secret. Third-party models use Unified Billing or a key stored on the gateway; the Worker holds no provider key. `flux-1-schnell` drops `width`, `height`, `seed`, `guidance`, `negativePrompt` (listed in `cloudflare-compat`). The FLUX.2 models (`@cf/black-forest-labs/flux-2-klein-9b`, `flux-2-klein-4b`, `flux-2-dev`) take `width`, `height`, `seed`, `guidance` (`steps` on `flux-2-dev` only) and up to four reference image input parts, as multipart form data sent straight to Workers AI (gateway options do not apply). Image sizes are in pixels; Pi AI's `aspectRatio` and `size` options have no Workers AI equivalent and are dropped (listed in `cloudflare-compat`).
- Pi AI is the third-party `earendil-works/pi` library; Pi harness: [pi.md](../harnesses/pi.md). Workers AI / AI Gateway products are in the cloudflare-ai skill (workers-ai; https://developers.cloudflare.com/workers-ai/).
- Source: https://developers.cloudflare.com/agents/models/pi-ai/ (cloudflare-docs commit 548ef49a0, retrieved 2026-12-23); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26

## Related

- [Models overview](./overview.md)
- [AI SDK provider](./ai-sdk.md)
