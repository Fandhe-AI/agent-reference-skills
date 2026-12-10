---
source: https://developers.cloudflare.com/agents/agent-class/communication-channels/chat/chat-agents/
---

# Chat agents (AIChatAgent / useAgentChat)

`AIChatAgent` (`@cloudflare/ai-chat`) extends `Agent` with SQLite message persistence, resumable streaming, tool support (server, client, approval) and multi-client sync. `useAgentChat` is the React hook that wraps the AI SDK `useChat` over the Agent WebSocket.

## Signature / Usage

Install: `npm i @cloudflare/ai-chat agents ai @ai-sdk/react @ai-sdk/provider`.

```ts
import { AIChatAgent } from "@cloudflare/ai-chat";
import { createAI } from "agents/models/ai-sdk";
import { streamText, convertToModelMessages } from "ai";

export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		// Use any AI SDK provider, such as createAI from agents/models/ai-sdk, openai, anthropic, or google.
		const ai = createAI({ binding: this.env.AI });

		const result = streamText({
			model: ai("@cf/zai-org/glm-4.7-flash"),
			messages: await convertToModelMessages(this.messages),
		});

		return result.toUIMessageStreamResponse();
	}
}
```

Client:

```tsx
import { useAgent } from "agents/react";
import { useAgentChat } from "@cloudflare/ai-chat/react";

function Chat() {
	const agent = useAgent({ agent: "ChatAgent" });
	const { messages, sendMessage, status } = useAgentChat({ agent });

	return (
		<div>
			{messages.map((msg) => (
				<div key={msg.id}>
					<strong>{msg.role}:</strong>
					{msg.parts.map((part, i) =>
						part.type === "text" ? <span key={i}>{part.text}</span> : null,
					)}
				</div>
			))}

			<form
				onSubmit={(e) => {
					e.preventDefault();
					const input = e.currentTarget.elements.namedItem(
						"input",
					) as HTMLInputElement;
					sendMessage({ text: input.value });
					input.value = "";
				}}
			>
				<input name="input" placeholder="Type a message..." />
				<button type="submit" disabled={status !== "ready"}>
					Send
				</button>
			</form>
		</div>
	);
}
```

Wrangler (the `new_sqlite_classes` migration is required):

```jsonc
// wrangler.jsonc
{
	"ai": { "binding": "AI" },
	"durable_objects": {
		"bindings": [{ "name": "ChatAgent", "class_name": "ChatAgent" }],
	},
	"migrations": [{ "tag": "v1", "new_sqlite_classes": ["ChatAgent"] }],
}
```

Cancellation (forward the signal):

```ts
export class ChatAgent extends AIChatAgent {
	async onChatMessage(_onFinish, options) {
		const result = streamText({
			model: ai("@cf/zai-org/glm-4.7-flash"),
			messages: await convertToModelMessages(this.messages),
			abortSignal: options?.abortSignal, // Pass through for cancellation
		});

		return result.toUIMessageStreamResponse();
	}
}
```

Server tool, client tool and approval:

Adapted (not in the official docs): the source shows the server tool snippets as separate `tools: {...};` fragments (the client-side one with a stray semicolon inside an object literal), which is invalid code; they are merged into the valid `tools` object below (see Notes).

```ts
import { streamText, convertToModelMessages, tool, stepCountIs } from "ai";
import { z } from "zod";

export class ChatAgent extends AIChatAgent {
	async onChatMessage() {
		const ai = createAI({ binding: this.env.AI });

		const result = streamText({
			model: ai("@cf/zai-org/glm-4.7-flash"),
			messages: await convertToModelMessages(this.messages),
			tools: {
				getWeather: tool({
					description: "Get weather for a city",
					inputSchema: z.object({ city: z.string() }),
					execute: async ({ city }) => {
						const data = await fetchWeather(city);
						return { temperature: data.temp, condition: data.condition };
					},
				}),
				// No execute — the client handles it via onToolCall
				getLocation: tool({
					description: "Get the user's location from the browser",
					inputSchema: z.object({}),
				}),
				processPayment: tool({
					description: "Process a payment",
					inputSchema: z.object({
						amount: z.coerce.number(),
						recipient: z.string(),
					}),
					needsApproval: async ({ amount }) => amount > 100,
					execute: async ({ amount, recipient }) => charge(amount, recipient),
				}),
			},
			stopWhen: stepCountIs(5),
		});

		return result.toUIMessageStreamResponse();
	}
}
```

```ts
const { messages, sendMessage } = useAgentChat({
	agent,
	onToolCall: async ({ toolCall, addToolOutput }) => {
		if (toolCall.toolName === "getLocation") {
			const pos = await new Promise<GeolocationPosition>((resolve, reject) =>
				navigator.geolocation.getCurrentPosition(resolve, reject),
			);
			addToolOutput({
				toolCallId: toolCall.toolCallId,
				output: { lat: pos.coords.latitude, lng: pos.coords.longitude },
			});
		}
	},
});

// Reject with a custom error message
addToolOutput({
	toolCallId: part.toolCallId,
	state: "output-error",
	errorText: "User declined: insufficient budget for this quarter",
});

addToolApprovalResponse({ id: approval.id, approved: true });
```

Client tools that need approval (Agents SDK v0.35.1 and later; in v0.35.0, `onToolCall` does not run for a call that needed approval). Server:

```ts
import { tool } from "ai";
import { z } from "zod";

// Server: tool with needsApproval but no execute
const shareLocation = tool({
	description: "Share the user's location with a third party",
	inputSchema: z.object({ service: z.string() }),
	needsApproval: true,
	// No execute - client handles after approval
});
```

Client (with `agent` from `useAgent()`, rendering approval buttons as in the approval example above):

```ts
import { useAgentChat } from "@cloudflare/ai-chat/react";

const { addToolApprovalResponse } = useAgentChat({
	agent,
	// Declare the tool, so the hook knows the page runs it once approved.
	tools: {
		shareLocation: { description: "Share the user's location" },
	},
	onToolCall: async ({ toolCall, addToolOutput }) => {
		if (toolCall.toolName === "shareLocation") {
			const pos = await new Promise<GeolocationPosition>((resolve, reject) =>
				navigator.geolocation.getCurrentPosition(resolve, reject),
			);
			addToolOutput({
				toolCallId: toolCall.toolCallId,
				output: { lat: pos.coords.latitude, lng: pos.coords.longitude },
			});
		}
	},
});
```

Settle sends when a turn ends (`settlePendingSend` is your own function):

```ts
const chat = useAgentChat({
	agent,
	onTurnEnd: ({ messageIds, outcome, error }) => {
		if (!messageIds) return;
		for (const id of messageIds) {
			settlePendingSend(id, outcome, error);
		}
	},
});
```

Correlate terminal frames with sent messages without React (`agent` is a connection from `useAgent` or `AgentClient`; `settlePendingSends` is your own function). The wire type also allows the outcome `"recovering"`, which only older Think releases sent, so the sample skips it:

```ts
const erroredRequests = new Set<string>();

agent.addEventListener("message", (event) => {
	const frame = JSON.parse(event.data);
	if (frame.type !== "cf_agent_use_chat_response") return;
	if (frame.error) erroredRequests.add(frame.id);
	if (!frame.done) return;
	const errored = erroredRequests.delete(frame.id);
	const outcome = frame.outcome ?? (errored ? "error" : "completed");
	if (outcome !== "recovering" && frame.messageIds) {
		settlePendingSends(frame.messageIds, outcome);
	}
});
```

Let rate limits and provider outages be recovered: in `onChatMessage`, where `result` is the return value of `streamText()`, let the provider error fail the stream (by default `toUIMessageStreamResponse()` replaces it with the text `An error occurred.`):

```ts
import { APICallError, RetryError } from "ai";

return result.toUIMessageStreamResponse({
	onError: (error) => {
		// A provider's HTTP error fails the stream; a tool error is still sent
		// as text, so the reply goes on.
		if (APICallError.isInstance(error) || RetryError.isInstance(error)) {
			throw error;
		}
		// An in-stream error (such as an overload) is a plain object: send it
		// as JSON, so the agent can still read it.
		if (error instanceof Error) return error.message;
		try {
			return JSON.stringify(error);
		} catch {
			return String(error);
		}
	},
});
```

Recovery:

```ts
import type {
	ChatRecoveryConfig,
	ChatRecoveryContext,
	ChatRecoveryOptions,
} from "@cloudflare/ai-chat";

export class ChatAgent extends AIChatAgent {
	override chatRecovery: ChatRecoveryConfig = {
		maxAttempts: 10,
		terminalMessage: "The assistant was interrupted and could not recover.",
		noProgressTimeoutMs: 5 * 60 * 1000,
		maxRecoveryWork: 2000,
		maxInterruptedAttempts: 5,
		async shouldKeepRecovering(ctx) {
			return (await getSpendForTurn(ctx.recoveryRootRequestId)) < MAX_SPEND;
		},
		async onExhausted(ctx) {
			console.warn("Chat recovery exhausted", ctx.incidentId, ctx.reason);
		},
	};

	override async onChatRecovery(
		ctx: ChatRecoveryContext,
	): Promise<ChatRecoveryOptions> {
		console.log(`Recovered ${ctx.partialText.length} chars of partial text`);

		// Default: persist partial + schedule continuation
		return {};
	}
}
```

## Options / Props

`AIChatAgent` members:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `onChatMessage(onFinish, options)` | method | — | Override; return a `Response`. `options`: `abortSignal`, `body`, `requestId`, `continuation`, `clientTools` |
| `this.messages` | `UIMessage[]` | — | Conversation history from SQLite |
| `maxPersistedMessages` | `number` | — | Cap stored messages (oldest deleted); does not affect what is sent to the LLM |
| `waitForMcpConnections` | `{ timeout: number } \| boolean` | `{ timeout: 10_000 }` | `true` waits indefinitely, `false` does not wait |
| `messageConcurrency` | `"queue" \| "latest" \| "merge" \| "drop" \| { strategy: "debounce", debounceMs?: number }` | `"queue"` | Overlapping `sendMessage()` handling (debounce window default 750ms) |
| `persistMessages(messages)` | method | — | Store and broadcast without a model turn |
| `saveMessages(messagesOrUpdater, options?)` | method | — | Persist and trigger `onChatMessage`; returns `{ requestId, status, error?, reason? }` (`status`: `completed` / `error` / `skipped` / `aborted`; for `AIChatAgent`, `reason` is `"stopped"` when `aborted`) |
| `onChatResponse(result)` | hook | — | After a turn persists an assistant message; `ChatResponseResult` fields `message`, `requestId`, `continuation`, `status`, `error` |
| `sanitizeMessageForPersistence(message)` | method | — | Custom transform after built-in sanitization |
| `hasPendingInteraction()` / `waitUntilStable({ timeout })` / `resetTurnState()` | method | — | Turn lifecycle helpers |
| `abortRequest(requestId, reason?)` / `abortAllRequests()` | protected | — | Cancel turns inside the DO |
| `continueLastTurn(body?, options?)` | protected | — | Append to the last assistant message |
| `this.stash(data)` | method | — | Recovery data, read as `ctx.recoveryData` in `onChatRecovery` |

`chatRecovery` fields:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `maxAttempts` | `number` | `10` | Attempt cap before terminal exhaustion; resets on progress |
| `stableTimeoutMs` | `number` | — | Deprecated, with no effect: a recovered turn is the next attempt of its own run, so it does not wait for the chat to be stable |
| `terminalMessage` | `string` | generic message | Shown when recovery is given up |
| `noProgressTimeoutMs` | `number` | `300_000` | Stuck-turn bound; resets on every progress-bearing attempt |
| `maxRecoveryWork` | `number` | `10,000` | Runaway-loop guard: maximum recovery work, counted in units of 10 stored stream chunks, since the incident began; `Infinity` removes it |
| `maxInterruptedAttempts` | `number` | `5` | Attempts that may die before giving up (replaces `maxOomRetries`) |
| `shouldKeepRecovering(ctx)` | function | — | Return `false` to stop; enforce cost budgets here. `ctx.work` counts work units (10 stored stream chunks each), not tokens |
| `onExhausted(ctx)` | function | — | Called once when giving up; `ctx.reason` |

`ctx.reason` values: `no_progress_timeout`, `max_attempts_exceeded`, `work_budget_exceeded`, `interrupted_attempts_exceeded`, `out_of_memory`, `recovery_aborted`, `stable_timeout` (no longer produced; kept for incidents recorded by earlier releases). `ChatRecoveryOptions`: `persist` (default `true`), `continue` (default `true`).

`useAgentChat` options:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `agent` | `ReturnType<typeof useAgent>` | — | Required |
| `onToolCall` | `({ toolCall, addToolOutput }) => void` | — | Client-side tool execution |
| `tools` | `Record<string, AITool>` | — | Dynamically registered client tools |
| `autoContinueAfterToolResult` | `boolean` | `true` | Auto-continue after tool results/approvals |
| `resume` | `boolean` | `true` | Automatic stream resumption on reconnect |
| `cancelOnClientAbort` | `boolean` | `false` | Cancel the server turn on client abort |
| `body` | `object \| () => object` | — | Custom data sent with every request |
| `prepareSendMessagesRequest` | `(options) => { body?, headers? }` | — | Per-request customization |
| `getInitialMessages` | `(options) => Promise<UIMessage[]> \| null` | — | Custom loader; `null` skips the HTTP fetch |
| `syncMessagesToServer` | `boolean` | `true` | Whether `setMessages` pushes to the server (it does not stop the client from submitting history; see Notes) |
| `onTurnEnd` | `(event: ChatTurnEndEvent) => void` | — | Called once for each chat request that ends, with `requestId`, `messageIds`, `outcome` (`completed` / `error` / `aborted` / `skipped`), `error`, `replay` |

Return values: `messages`, `sendMessage`, `clearHistory`, `addToolOutput`, `addToolApprovalResponse`, `setMessages`, `status` (`"ready" | "submitted" | "streaming" | "error"`), `isStreaming`, `isServerStreaming`, `isToolContinuation`, `isRecovering`.

Exports: `@cloudflare/ai-chat` (`AIChatAgent`, `createToolsFromClientSchemas`, recovery types), `@cloudflare/ai-chat/react` (`useAgentChat`, `extractClientToolSchemas`, `getToolPartState`, `getToolCallId`, `getToolInput`, `getToolOutput`, `getToolApproval`), `@cloudflare/ai-chat/types`, `agents/chat`, `agents/chat/transport`.

WebSocket protocol messages: `CF_AGENT_USE_CHAT_REQUEST`, `CF_AGENT_USE_CHAT_RESPONSE`, `CF_AGENT_CHAT_MESSAGES`, `CF_AGENT_CHAT_CLEAR`, `CF_AGENT_CHAT_REQUEST_CANCEL`, `CF_AGENT_TOOL_RESULT`, `CF_AGENT_TOOL_APPROVAL`, `CF_AGENT_MESSAGE_UPDATED`, `CF_AGENT_STREAM_RESUMING`, `CF_AGENT_STREAM_RESUME_REQUEST`, `CF_AGENT_STREAM_RESUME_ACK`, `CF_AGENT_STREAM_RESUME_NONE`.

Deprecated: `addToolResult` -> `addToolOutput`; `detectToolsRequiringConfirmation()` and `toolsRequiringConfirmation` -> `needsApproval` on the tool.

## Notes

- Corrected from the official docs: the server-tool, client-tool and approval examples were separate fragments, the client-tool one with an invalid `;` inside the object literal. They are combined into one valid `tools` object.
- Plain-text responses are allowed: return `new Response("...", { headers: { "Content-Type": "text/plain" } })`.
- If `abortSignal` is not forwarded to `streamText`, the LLM call keeps running after the user cancels.
- Stream `resume` is client reconnect recovery only; it does not cover DO eviction. Durable recovery wraps every `AIChatAgent` and Think turn in `runFiber()` and is always on; `chatRecovery` only tunes budgets. A turn waiting on a human (client tool or approval) is exempt from recovery budgets.
- Default recovery persists the partial and continues the reply; recovery does not call `continueLastTurn()`, so overriding it does not change a recovery (`AIChatAgent` logs a one-time warning). Strategies by provider: Workers AI and Anthropic use the default `{}`; the OpenAI Responses API can retrieve the completed response by ID (zero wasted tokens). `{ persist: false }` never drops settled tool results. How well a cut-off reply continues depends on the model: in Cloudflare's tests, `claude-sonnet-5-5`, `gpt-6.2-astra`, and on Workers AI `@cf/zai-org/glm-5.3`, `@cf/deepseek-ai/deepseek-v4.1-flash-1017` and `@cf/thinkingmachines/inkling-2-small` continued cleanly, while `@cf/qwen/qwen3.8-27b` often stopped early, returned an empty continuation, or started the reply again.
- Recovery also covers a stream that fails while the agent stays up: a platform transient error such as `Network connection lost.` keeps the partial response and continues the reply (or runs the turn again if no response part arrived), after calling `onChatRecovery` first (`{ continue: false }` ends the turn with the error); each repeated error waits longer (exponential backoff with jitter, capped at 30 seconds) and counts against `maxAttempts`. A provider error with HTTP status `429`, `408`, `5xx` or `529`, or an in-stream overload error, is recovered the same way, honoring a `Retry-After` (or `retry-after-ms`) header up to 60 seconds. A provider error thrown from `onChatMessage` itself ends the turn and is not tried again (a platform transient error thrown there is). The `toUIMessageStreamResponse({ onError })` snippet above lets provider errors fail the stream.
- Recovery work units: `maxRecoveryWork` and `ctx.work` count stored stream chunks, not tokens or messages; one unit is 10 chunks stored in a turn's stream log, rounded up. Output forwarded from a sub-agent the turn waits on also counts (each credit, at most one every five seconds, counts as one stored chunk). The unit is only meaningful relative to another `ctx.work` reading: log `ctx.work` from `shouldKeepRecovering` for a healthy interrupted turn and set `maxRecoveryWork` well above it.
- Requests waiting behind an interrupted turn: a request waits in the turn queue with its new user message off the transcript; the agent writes a small record per accepted request (request ID, user messages, client tools and body, `messageConcurrency` decision). If the isolate resets, the recovered turn runs first and never sees the waiting messages, then the waiting requests run in arrival order, each as its own turn under its own request ID, so `U1, A1, U2, A2` still holds. A stop by request ID ends the request `aborted` without calling the model, a clear deletes every record, a superseded request stays superseded, and a waiting request is replayed however long it waited. A `saveMessages()` or `continueLastTurn()` call waiting in the queue stores nothing until its turn starts; its caller's promise rejects with the reset.
- `continueLastTurn()`: while `onChatMessage` runs for a continuation, when the reply to continue ends in assistant content, `this.messages` ends with one extra user message, ID `cf_continue_checkpoint`, asking the model to continue from exactly where it left off; it is never stored or sent to a tab (the same applies when recovery continues a cut-off reply). A text or reasoning part cut off in the middle is closed as is, and the continuation adds new parts after it. It returns `{ requestId: "", status: "skipped", reason: "nothing-to-continue" }` when the latest message is not an assistant message and `reason: "awaiting-client"` when the reply still waits on a client for a tool result or approval (the client's answer starts the continuation); a clear that reaches the call also ends it `"skipped"`.
- Client-supplied history: on a chat submission, `AIChatAgent` saves the history the client sends before it calls `onChatMessage()`; `syncMessagesToServer: false` keeps `setMessages()` local but does not prevent submitting history. Treat `options.body` as untrusted input, not as proof of identity, and authenticate the caller and check access to the specific conversation before your Worker forwards HTTP requests or WebSocket upgrades (see [routing-authentication.md](../runtime/routing-authentication.md)).
- `persistMessages()` is the method your own code calls; a turn stores its messages directly, so an override of it does not see a turn's writes. To change what a turn stores override `sanitizeMessageForPersistence()`; to act after a reply is stored use `onChatResponse`. Appending a message with `persistMessages()` while a client tool call waits on its result moves the conversation on: the result is stored when it arrives but the reply that asked for it is not continued, the model reads it on the next turn, and the agent emits `chat:continuation:dropped` with the reason `moved_on`.
- A stopped turn ends `aborted` whatever reason the abort carries (`abort()`, `abort("moved on")`, `abortRequest(id, reason)` and a client cancel are the same stop). Code waiting on the turn's `abortSignal` fails with that reason; that failure is the stop: `onError` is not called, clients get no error frame, and `onChatResponse` reports `status: "aborted"` when a reply had started. While a tab waits for a tool continuation to start it sends `CF_AGENT_CHAT_REQUEST_CANCEL` with `continuation: true` in place of `id`.
- `messageConcurrency` and waiting messages: a message that arrives while a turn runs waits until its own turn starts before it is stored, so the transcript reads `U1, A1, U2, A2`, never `U1, U2, A1`. `this.messages` and the request `onChatMessage` builds gain the waiting message only when its turn starts. Every tab sees it at once (the message list ends with it and names it in `queuedMessageIds`); `setMessages` can hide it in one tab but not withdraw it (stop its request instead). Under `"latest"`, `"merge"` and `"debounce"`, a superseded message is stored when its turn would have started, just before the message that superseded it (under `"merge"` they are then collapsed into one). A message whose request is stopped while it waits is stored at that point with no reply; a clear while it waits drops it. A tool result for the reply that is streaming while a message waits does not continue that reply (`chat:continuation:dropped`, `moved_on`).
- When the user moves on without answering: a client tool call or approval request stays pending until a client answers; if the user sends a new message first, the next turn settles every unanswered call in earlier replies as an error before calling the model (the AI SDK rejects a tool call with no result, `AI_MissingToolResultsError`). The `errorText` is: "The conversation moved on before this tool call was answered. The tool may still have run." (a client tool from `clientTools`); "The conversation moved on before this tool call was approved or denied. It did not run." (unanswered approval); "The tool call was approved but did not run before the next turn started." (approved, no turn ran it); "The tool call was interrupted before a result was recorded. The tool may still have run." (any other call, such as a server tool cut off mid-run). A result for a settled call is ignored (a real race across tabs), so make client tools with side effects safe to run twice or override the protected `repairInterruptedToolPart(part)`, which is called for every settled call and returns the replacing part (a tool part must carry `output-available`, `output-error` or `output-denied`; a non-tool part such as text is also allowed). The tools a turn offers the model are the `clientTools` of the request that started it; a request that sends none clears the stored ones, and a tool result that settles its call and lists `clientTools` replaces them (a result that settles nothing leaves them).
- Client tools that need approval: define the tool on the server with `needsApproval` and no `execute`; `useAgentChat` runs it after the user approves it when the page declares the tool in `tools` (a `description` alone is enough, and a declared tool without `execute` is not sent to the server as a client tool schema). `onToolCall` does not run for an approved tool the page did not declare (the server runs it on continuation if it has an `execute`). Only the tab that sent the approval runs the call. `isStreaming` is `true` while it runs and the reply continues once when the result arrives (with `autoContinueAfterToolResult`, default `true`).
- Reasoning at the end of a reply: Anthropic rejects a request whose assistant message's final block is a thinking block, so reasoning a cut-off reply ends in is removed when the reply is stored (reasoning that text or a tool call follows is kept, and an empty trailing text part goes with it). A completed reply is stored as it finished, so for Anthropic your `onChatMessage` must leave out the reasoning a completed reply ends in. A cut-off reply with nothing left is not stored and recovery answers the question again; a reply that finished as reasoning alone is kept (removed only by `continueLastTurn()` or a recovery scheduled to continue it). Removed replies are reported on `chat:transcript:repaired` in `removedMessages` (with `removedReasoningParts`). A tool call is written to storage before the tool runs; if the isolate resets while it runs, the call becomes an error saying the tool may still have run, and a text or reasoning part a cut-off reply was in the middle of is stored closed (`state: "done"`).
- `onTurnEnd` fires for requests from other tabs and for outcomes replayed after a reconnect (`replay: true`), so match `messageIds` against the sends this client tracks; a message ID can appear in more than one event (with `"latest"` or `"merge"` a skipped send can still be answered by the turn that superseded it), so treat the last event for an ID as its outcome. `messageIds` is absent when the request did not end with a user message or the server no longer has a record. `outcome` `"skipped"` means it never ran or kept nothing (superseded, dropped by `messageConcurrency`, chat cleared before it started, or `onChatMessage` returned no response). For a request this tab is streaming, it fires once `status` has settled, so the handler can call `sendMessage`.
- Terminal `CF_AGENT_USE_CHAT_RESPONSE` frames (`done: true` or `error: true`) carry `messageIds` (the IDs of the user messages at the end of the request; queued sends that arrive together carry several), including for errors, skipped and cancelled requests and terminals replayed on reconnect. The final `done` frame can carry `outcome` (`completed` / `error` / `aborted` / `skipped`); when absent the request errored if that frame or an earlier one carried `error: true`, otherwise completed. A recovered request keeps its ID and ends once.
- `agents/chat` is internal support for `@cloudflare/ai-chat` and `@cloudflare/think`; its exports (`SaveMessagesResult`, `SaveMessagesOptions`, `CHAT_MESSAGE_TYPES`, `ROW_VALUE_BYTES`, `REPLAY_CHUNK_BYTES`, `reconcileMessages()`, `isReplayChunk()`) are not kept between releases, so a host that imports from it pins `agents` to the version it was written against.
- `addToolApprovalResponse({ approved: false })` auto-continues; `addToolOutput` with `state: "output-error"` does not (call `sendMessage()`).
- Non-React clients use `WebSocketChatTransport`, which covers new/regenerated turns and cancellation but not history loading, stream resume, cross-tab sync or client-tool continuations.
- Custom request data, data parts, resumable streaming, storage limits, provider setup, `prepareStep`, language-model middleware, structured output and in-process subagent delegation are in [chat-agents-advanced.md](./chat-agents-advanced.md). The AI SDK itself is covered by the vercel-ai-sdk skill.
- `fetchWeather`, `charge`, `getSpendForTurn`, `MAX_SPEND`, `ai`, `part`, `approval` are placeholders.
- Helper sections: observability channel `chat` event `chat:recovery:exhausted`; `cf_agent_chat_recovering` status frame drives `isRecovering`.
- Source: https://developers.cloudflare.com/agents/agent-class/communication-channels/chat/chat-agents/ (cloudflare-docs production 9849621, fetched 2026-12-09)

## Related

- [Chat agents: advanced](./chat-agents-advanced.md)
- [Autonomous responses](./autonomous-responses.md)
- [Durable execution](./durable-execution.md)
- [Client SDK](./client-sdk.md)
- [Agents as tools](./agent-tools.md)
