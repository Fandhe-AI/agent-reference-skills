---
source: https://developers.cloudflare.com/agents/agent-class/communication-channels/chat/chat-agents/
---

# Chat agents: data parts, streaming, providers and advanced patterns

Continuation of the chat-agents page for `AIChatAgent`: custom request data, typed data parts, resumable streaming, storage limits, provider setup, and AI SDK patterns inside `onChatMessage` (prepareStep, middleware, structured output, in-process subagents).

## Signature / Usage

Custom request data:

```ts
const { messages, sendMessage } = useAgentChat({
	agent,
	body: {
		timezone: Intl.DateTimeFormat().resolvedOptions().timeZone,
		locale: navigator.language,
	},
});

// Server
export class ChatAgent extends AIChatAgent {
	async onChatMessage(_onFinish, options) {
		const { timezone, locale } = options?.body ?? {};
		// ...
	}
}
```

Per-request headers:

```ts
const { messages, sendMessage } = useAgentChat({
	agent,
	prepareSendMessagesRequest: async ({ messages, trigger }) => ({
		headers: { Authorization: `Bearer ${await getToken()}` },
		body: { requestedAt: Date.now() },
	}),
});
```

Writing data parts on the server:

```ts
import {
	streamText,
	convertToModelMessages,
	createUIMessageStream,
	createUIMessageStreamResponse,
} from "ai";

export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		const ai = createAI({ binding: this.env.AI });

		const stream = createUIMessageStream({
			execute: async ({ writer }) => {
				const result = streamText({
					model: ai("@cf/zai-org/glm-4.7-flash"),
					messages: await convertToModelMessages(this.messages),
				});

				// Merge the LLM stream
				writer.merge(result.toUIMessageStream());

				// Write a data part — persisted to message.parts
				writer.write({
					type: "data-sources",
					id: "src-1",
					data: { query: "agents", status: "searching", results: [] },
				});

				// Later: update the same part in-place (same type + id)
				writer.write({
					type: "data-sources",
					id: "src-1",
					data: {
						query: "agents",
						status: "found",
						results: ["Agents SDK docs", "Durable Objects guide"],
					},
				});
			},
		});

		return createUIMessageStreamResponse({ stream });
	}
}
```

Reading typed data parts and transient parts:

```ts
import { useAgentChat } from "@cloudflare/ai-chat/react";
import type { UIMessage } from "ai";

type ChatMessage = UIMessage<
	unknown,
	{
		sources: { query: string; status: string; results: string[] };
		usage: { model: string; inputTokens: number; outputTokens: number };
	}
>;

const { messages } = useAgentChat<unknown, ChatMessage>({ agent });

// Typed access — no casts needed
for (const msg of messages) {
	for (const part of msg.parts) {
		if (part.type === "data-sources") {
			console.log(part.data.results); // string[]
		}
	}
}

const [thinking, setThinking] = useState(false);

const { messages: m2 } = useAgentChat<unknown, ChatMessage>({
	agent,
	onData(part) {
		if (part.type === "data-thinking") {
			setThinking(true);
		}
	},
});
```

```ts
writer.write({
	transient: true,
	type: "data-thinking",
	data: { model: "glm-4.7-flash", startedAt: new Date().toISOString() },
});
```

Resumable streaming and stop:

```tsx
const { messages, stop } = useAgentChat({ agent });

return <button onClick={stop}>Stop</button>;

// Disable resume
const { messages: m3 } = useAgentChat({ agent, resume: false });
```

Context vs storage:

```ts
export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		const result = streamText({
			model: ai("@cf/zai-org/glm-4.7-flash"),
			messages: pruneMessages({
				// LLM context limit
				messages: await convertToModelMessages(this.messages),
				reasoning: "before-last-message",
				toolCalls: "before-last-2-messages",
			}),
		});

		return result.toUIMessageStreamResponse();
	}
}
```

Providers (inside `onChatMessage`):

```ts
import { createAI } from "agents/models/ai-sdk";
import { createOpenAI } from "@ai-sdk/openai";
import { createAnthropic } from "@ai-sdk/anthropic";

const ai = createAI({ binding: this.env.AI });
const workersAi = streamText({
	model: ai("@cf/zai-org/glm-4.7-flash"),
	messages: await convertToModelMessages(this.messages),
});

const openai = createOpenAI({ apiKey: this.env.OPENAI_API_KEY });
const viaOpenAI = streamText({
	model: openai.chat("gpt-6.2-sol"),
	messages: await convertToModelMessages(this.messages),
});

const anthropic = createAnthropic({ apiKey: this.env.ANTHROPIC_API_KEY });
const viaAnthropic = streamText({
	model: anthropic("claude-sonnet-5-6"),
	messages: await convertToModelMessages(this.messages),
});
```

`prepareStep` loop control:

```ts
import { streamText, convertToModelMessages, tool, stepCountIs } from "ai";
import { z } from "zod";

export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		const result = streamText({
			model: cheapModel, // Default model for simple steps
			messages: await convertToModelMessages(this.messages),
			tools: {
				search: searchTool,
				analyze: analyzeTool,
				summarize: summarizeTool,
			},
			stopWhen: stepCountIs(10),
			prepareStep: async ({ stepNumber, messages }) => {
				// Phase 1: Search (steps 0-2)
				if (stepNumber <= 2) {
					return {
						activeTools: ["search"],
						toolChoice: "required", // Force tool use
					};
				}

				// Phase 2: Analyze with a stronger model (steps 3-5)
				if (stepNumber <= 5) {
					return {
						model: expensiveModel,
						activeTools: ["analyze"],
					};
				}

				// Phase 3: Summarize
				return { activeTools: ["summarize"] };
			},
		});

		return result.toUIMessageStreamResponse();
	}
}
```

Language model middleware:

Adapted (not in the official docs): the official example reads a top-level `text` from `doGenerate()`, which does not exist in `LanguageModelV3` results (they carry a `content` array), and it only covers `generateText`. This version masks `text` parts in `result.content`, and adds `wrapStream` so the `streamText` call below is covered too.

```ts
import { streamText, convertToModelMessages, wrapLanguageModel } from "ai";
import type {
	LanguageModelV3Middleware,
	LanguageModelV3StreamPart,
} from "@ai-sdk/provider";

const mask = (s: string) => s.replace(/\b\d{3}-\d{2}-\d{4}\b/g, "[REDACTED]");

const guardrailMiddleware: LanguageModelV3Middleware = {
	specificationVersion: "v3",

	wrapGenerate: async ({ doGenerate }) => {
		const result = await doGenerate();
		return {
			...result,
			content: result.content.map((part) =>
				part.type === "text" ? { ...part, text: mask(part.text) } : part,
			),
		};
	},

	wrapStream: async ({ doStream }) => {
		const { stream, ...rest } = await doStream();
		// Buffer each text block until `text-end`, so a value split across
		// `text-delta` chunks cannot leak.
		const buffers = new Map<string, string>();

		const transform = new TransformStream<
			LanguageModelV3StreamPart,
			LanguageModelV3StreamPart
		>({
			transform(chunk, controller) {
				if (chunk.type === "text-delta") {
					buffers.set(chunk.id, (buffers.get(chunk.id) ?? "") + chunk.delta);
				} else if (chunk.type === "text-end") {
					controller.enqueue({
						type: "text-delta",
						id: chunk.id,
						delta: mask(buffers.get(chunk.id) ?? ""),
					});
					buffers.delete(chunk.id);
					controller.enqueue(chunk);
				} else {
					controller.enqueue(chunk);
				}
			},
		});

		return { stream: stream.pipeThrough(transform), ...rest };
	},
};

export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		const model = wrapLanguageModel({
			model: baseModel,
			middleware: [guardrailMiddleware],
		});

		const result = streamText({
			model,
			messages: await convertToModelMessages(this.messages),
		});

		return result.toUIMessageStreamResponse();
	}
}
```

Structured output inside a tool:

```ts
import {
	streamText,
	generateObject,
	convertToModelMessages,
	tool,
	stepCountIs,
} from "ai";
import { z } from "zod";

export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		const result = streamText({
			model: myModel,
			messages: await convertToModelMessages(this.messages),
			tools: {
				extractContactInfo: tool({
					description:
						"Extract structured contact information from the conversation",
					inputSchema: z.object({
						text: z.string().describe("The text to extract contact info from"),
					}),
					execute: async ({ text }) => {
						const { object } = await generateObject({
							model: myModel,
							schema: z.object({
								name: z.string(),
								email: z.string().email(),
								phone: z.string().optional(),
							}),
							prompt: `Extract contact information from: ${text}`,
						});
						return object;
					},
				}),
			},
			stopWhen: stepCountIs(5),
		});

		return result.toUIMessageStreamResponse();
	}
}
```

In-process subagent with `ToolLoopAgent` (and preliminary results):

```ts
import {
	ToolLoopAgent,
	streamText,
	convertToModelMessages,
	tool,
	stepCountIs,
} from "ai";
import { z } from "zod";

// Define a reusable research agent with its own tools and instructions
const researchAgent = new ToolLoopAgent({
	model: researchModel,
	instructions: "You are a research assistant. Be thorough and cite sources.",
	tools: { webSearch: webSearchTool },
	stopWhen: stepCountIs(10),
});

export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		const result = streamText({
			model: orchestratorModel,
			messages: await convertToModelMessages(this.messages),
			tools: {
				deepResearch: tool({
					description: "Research a topic in depth",
					inputSchema: z.object({
						topic: z.string().describe("The topic to research"),
					}),
					async *execute({ topic }) {
						// Preliminary result — the client sees "searching" immediately
						yield { status: "searching", topic, summary: undefined };

						const { text } = await researchAgent.generate({ prompt: topic });

						// Final result — sent to the model for its next step
						yield { status: "done", topic, summary: text };
					},
				}),
			},
			stopWhen: stepCountIs(5),
		});

		return result.toUIMessageStreamResponse();
	}
}
```

## Options / Props

Data part patterns:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Reconciliation | same `type` + `id` | — | Updates in place; persisted. Progressive state (searching to found) |
| Append | no `id` or a different `id` | — | Appends; persisted. Log entries, multiple citations |
| Transient | `transient: true` | — | Not added to `message.parts` and not persisted; consumed through `onData` |

Streaming and storage controls:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `resume` | `boolean` | `true` | Buffer chunks in SQLite and resume after reconnect |
| `cancelOnClientAbort` | `boolean` | `false` | Browser abort/cleanup also cancels the server turn; explicit `stop()` always cancels |
| `maxPersistedMessages` | `number` | — | How many messages SQLite stores |
| `pruneMessages()` | AI SDK function | — | What the model sees (LLM context) |
| Large messages | automatic | split across rows above 7.9 MB of serialized JSON | `AIChatAgent` stores messages through Sessions; a message larger than one SQLite row value is split across rows and read back byte for byte |
| `onData(part)` | `useAgentChat` callback | — | Receives data parts including transient ones |
| `body` | `object \| () => object` | — | Custom data on every request; read as `options.body` on the server |

`prepareStep` may return overrides for `model`, `activeTools`, `toolChoice`, `system`, `messages`. Built-in AI SDK middlewares: `extractReasoningMiddleware`, `defaultSettingsMiddleware`, `simulateStreamingMiddleware`.

## Notes

- Adapted from the official docs: the language model middleware example reads `result.content` (an array of parts) instead of a top-level `text`, sets `specificationVersion: "v3"`, and adds a `wrapStream` so streamed output is masked. The stream part shapes (`text-delta` with `id` / `delta`, `text-end` with `id`) follow the AI SDK skill; its documented middleware page targets `LanguageModelV4Middleware` / `specificationVersion: "v4"`, so use the matching V-number for your installed `ai` major.
- Masking each `text-delta` independently can miss values split across deltas, so the example buffers each text block until `text-end` (output for that block is delayed and held in memory). Reasoning parts and tool input are not masked.
- `body` is supplied by the client: the current official example sends preferences (`timezone`, `locale`) rather than a `userId`. Treat `options.body` as untrusted input, not as proof of identity; derive the user from the authenticated connection/route (see [routing-authentication.md](../runtime/routing-authentication.md)).
- Streams resume automatically after reconnect with no configuration: chunks are buffered in SQLite, the server keeps streaming while the client is away, and a reconnecting client receives all buffered chunks and then live data. Generic client stream abort stays local to the browser, so the server turn keeps running.
- `onData` fires on new messages, stream resumption and cross-tab broadcasts.
- Large messages: a message larger than one SQLite row value (7.9 MB of serialized JSON) is split across rows and read back byte for byte, so a large tool output is kept whole; nothing is compacted or truncated and there is no `metadata.compactedToolOutputs`. A single streamed chunk larger than 1.9 MB of serialized JSON still reaches connected clients live but is left out of stream replay, so a client that reconnects mid-stream gets the finished message instead of that chunk. Earlier versions compacted rows at roughly 1.8 MB (tool output summary, then text truncation).
- `maxPersistedMessages` and `pruneMessages()` are independent controls for storage and LLM context; large messages are split across rows automatically.
- Reconcile tool calls across transcript updates: when a client resubmits a transcript, `AIChatAgent` reconciles assistant messages against server state before storing them, which keeps tool results attached to the right turn when a provider reuses a `toolCallId`. Custom chat hosts can use `reconcileMessages()` from `agents/chat`, which matches messages against server rows one-to-one and checks the tool name and input as well as the call ID. It replaces `resolveToolMergeId()`, which is removed because its conversation-wide lookup could match the wrong turn when call IDs repeat. `agents/chat` exports are not kept between releases (see [chat-agents.md](./chat-agents.md)).
- Providers: the server decides the model, the client need not change. Keys come from `this.env` secrets (`wrangler secret put OPENAI_API_KEY`), never from code. Model IDs (`gpt-4o`, `claude-sonnet-4-20250514`, `@cf/zai-org/glm-4.7-flash`) are verbatim from the source.
- Multiple middlewares compose in order: `[first, second]` applies as `first(second(model))`. The guardrail example's `wrapGenerate` only intercepts non-streaming generation (e.g. `generateObject`/`generateText`); `streamText` uses `wrapStream`, so that middleware as written would not redact streamed output. This is a caveat on the source example, not a change to it.
- `ToolLoopAgent` is for in-process subagents, not a replacement for `streamText` in `onChatMessage` (which needs `this.env`, `this.messages`, `options.body`). The research agent has its own token budget; only the summary returns to the parent. Durable Object sub-agents are in [sub-agents.md](./sub-agents.md) and retained streaming tools in [agent-tools.md](./agent-tools.md).
- Each `yield` from an async-generator `execute` updates the client tool part with `preliminary: true`; the last yielded value is the final output.
- AI SDK concepts (`prepareStep`, `wrapLanguageModel`, `generateObject`, `ToolLoopAgent`, preliminary tool results) belong to the vercel-ai-sdk skill.
- Placeholders (defined elsewhere in an application): `pruneMessages` (exported by `ai`), `agent`, `getToken`, `ai`, `cheapModel`, `expensiveModel`, `searchTool`, `analyzeTool`, `summarizeTool`, `baseModel`, `myModel`, `researchModel`, `orchestratorModel`, `webSearchTool`.
- The snippets are consecutive excerpts, not one file; JS variants from the source are omitted.
- Source: https://developers.cloudflare.com/agents/agent-class/communication-channels/chat/chat-agents/ (cloudflare-docs production 9849621, fetched 2026-12-09); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26

## Related

- [Chat agents](./chat-agents.md)
- [Sub-agents](./sub-agents.md)
- [Agents as tools](./agent-tools.md)
- [Client SDK](./client-sdk.md)
