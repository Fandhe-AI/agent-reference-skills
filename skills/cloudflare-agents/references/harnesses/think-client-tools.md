---
source: https://developers.cloudflare.com/agents/harnesses/think/client-tools/
---

# Think client tools

Think supports tools that execute in the browser. The client sends serializable tool schemas in the chat request body, Think merges them with server tools, and when the model calls a client tool the call is routed to the client.

## Signature / Usage

```tsx
import { useAgent } from "agents/react";
import { useAgentChat } from "@cloudflare/think/react";

const tools = {
	getUserTimezone: {
		description: "Get the user's timezone from their browser",
		parameters: { type: "object" as const, properties: {} },
		execute: async () => Intl.DateTimeFormat().resolvedOptions().timeZone,
	},
	getUserLanguage: {
		description: "Get the language the user's browser is set to",
		parameters: { type: "object" as const, properties: {} },
		execute: async () => navigator.language,
	},
};

function Chat() {
	const agent = useAgent({ agent: "MyAgent" });
	const { messages, sendMessage } = useAgentChat({
		agent,
		tools,
		onToolCall: async ({ toolCall, addToolOutput }) => {
			const tool = tools[toolCall.toolName as keyof typeof tools];
			if (!tool) {
				addToolOutput({
					toolCallId: toolCall.toolCallId,
					state: "output-error",
					errorText: `No client tool named ${toolCall.toolName}`,
				});
				return;
			}
			addToolOutput({
				toolCallId: toolCall.toolCallId,
				output: await tool.execute(),
			});
		},
	});

	// ... render chat UI
}
```

## Options / Props

### `messageConcurrency`

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `"queue"` | string | default | Queue every submit and process in order. |
| `"latest"` | string | — | Keep only the latest overlapping submission; superseded ones persist their user messages but start no model turn. |
| `"merge"` | string | — | Queue overlapping submissions, then collapse trailing user messages into one combined turn before the latest queued turn runs. |
| `"drop"` | string | — | Ignore overlapping submits entirely; messages are not persisted. |
| `{ strategy: "debounce", debounceMs?: number }` | object | `debounceMs` 750 | Trailing-edge latest with a quiet window. |

### `ChatOptions` for sub-agent RPC client tools

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `signal` | `AbortSignal` | — | Cancel the turn. |
| `clientTools` | `{ name, description, parameters }[]` | — | Tool schemas registered for the turn (like the WebSocket `clientTools` field). |
| `onClientToolCall` | `async ({ toolName, input }) => output` | — | Executes the call; output must be JSON-serializable. |

## Notes

- Client tools are tools without a server `execute`: they only have a schema. For most apps prefer defining tools on the server and using `onToolCall` for browser-only execution; the `tools` option suits SDKs/platforms where the browser decides the tool surface at runtime. Client tools are merged after server tools, so a same-named client tool overrides a server tool (for example a workspace tool) for that turn.
- The browser decides what a client tool does, so treat tool inputs from the model as untrusted before acting on them in the page (for example before reading the clipboard, which also needs user permission).
- Over RPC `chat()` there is no WebSocket, so pass `clientTools` and `onClientToolCall` via `ChatOptions`. Without `onClientToolCall` the tools are registered but have no result, and the turn ends with a dangling tool call.
- RPC behavior: schemas and executor are per-turn and never persisted; if eviction interrupts a mid-flight client-tool call, chat recovery errors the orphaned call and the model proceeds (re-invoke `chat()` with both options to re-run). A throw in `onClientToolCall` surfaces as an `output-error` tool error and the turn continues. No approval gate (`needsApproval` does not apply); gate inside your executor. Aborting via `signal` does not cancel an in-flight `onClientToolCall`.
- On the client, pass the tools to `useAgentChat` as `tools` and run them in `onToolCall`: the hook sends the schema of each tool that has an `execute` with every request, and when the model calls one, `onToolCall` runs it and sends its output back with `addToolOutput`. `parameters` is a JSON Schema object describing the tool's input. A tool in `tools` without an `execute` is not sent. A tool the server declares in `getTools()` without an `execute` still reaches the client: its calls come to `onToolCall` the same way. `useAgentChat` does not run `execute` by itself: `onToolCall` must answer every call, with an output or an error, or the turn waits for a result.
- Tool approval works for both server-side and client-side tools. With `needsApproval` on a server tool, when it returns `true`: Think sends the tool call to the client with a pending approval state, the conversation pauses, the client shows an approval UI and sends `CF_AGENT_TOOL_APPROVAL` (approve or deny), an approved tool runs and the conversation continues, and a denial reason is returned to the model as the tool result. A tool call that waits for approval is a tool part in the `approval-requested` state; answer it with `addToolApprovalResponse`, passing the part's approval ID. For the full protocol, see https://github.com/cloudflare/agents/blob/main/docs/agents/client-tools-continuation.md.
- A result sent with `state: "output-error"` does not ask for a continuation itself: when it is the only result, it is stored and the turn does not continue; when another result in the same batch asks to continue, the turn continues with both.
- Message concurrency: a message that arrives while a turn runs waits until its own turn starts before it is stored in the Session, as a child of the reply it waited behind. Each turn answers its own message (`U1, A1, U2, A2`), and the model never sees a question queued behind the turn it is answering. Every tab sees the waiting message at once (the message list ends with it and names it in `queuedMessageIds`, and `useAgentChat` draws it after the streaming reply). A superseded message under `"latest"`, `"merge"`, or `"debounce"`, or a message whose request is stopped while it waits, is stored when its turn would have started; a clear drops it. Concurrency strategies apply only to `submit-message` requests: regenerations, tool continuations, approvals, clears, `saveMessages`, durable `submitMessages` submissions, and `continueLastTurn` keep their serialized behavior.
- Adapted from the official docs: the `getModel()` body that the source elides as `/* ... */` in the server-side approval example is shown in full (`createAI` from `agents/models/ai-sdk`).
- Source: https://developers.cloudflare.com/agents/harnesses/think/client-tools/ (cloudflare-docs production 9849621, fetched 2026-12-09)
- Auto-continuation: after a client tool result Think continues without a new user message (`continuation: true` in `TurnContext`). With several client tool calls in one turn it waits for all results before a single continuation; an immediate resume request attaches to a pending continuation instead of starting a duplicate.
- Durable recovery is always on: a turn paused on an approval prompt or a client tool call is parked, not failed, when the Durable Object is evicted; the eventual approval or result resumes the conversation.
- Multi-tab: streaming responses and tool-call states (pending, result, approval) are broadcast to all connected WebSocket clients; programmatic `chat()` turns and `clearMessages()` also broadcast.
- Distinction: `useAgentChat` here is from `@cloudflare/think/react` (the `@cloudflare/ai-chat/react` hook belongs to chat agents in the sibling agent-class category); AI SDK UI hooks belong to `vercel-ai-sdk`.

### Server-side approval

Adapted (not in the official docs): the `getModel()` body is shown in full instead of `/* ... */`.

```ts
import { Think } from "@cloudflare/think";
import { createAI } from "agents/models/ai-sdk";
import { tool, type ToolSet } from "ai";
import { z } from "zod";

export class MyAgent extends Think<Env> {
	getModel() {
		return createAI({ binding: this.env.AI })(
			"@cf/deepseek-ai/deepseek-v4.1-flash-1017",
		);
	}

	getTools(): ToolSet {
		return {
			calculate: tool({
				description: "Perform a calculation",
				inputSchema: z.object({
					a: z.number(),
					b: z.number(),
					operator: z.enum(["+", "-", "*", "/"]),
				}),
				needsApproval: async ({ a, b }) =>
					Math.abs(a) > 1000 || Math.abs(b) > 1000,
				execute: async ({ a, b, operator }) => {
					const ops: Record<string, (x: number, y: number) => number> = {
						"+": (x, y) => x + y,
						"-": (x, y) => x - y,
						"*": (x, y) => x * y,
						"/": (x, y) => x / y,
					};
					return { result: ops[operator](a, b) };
				},
			}),
		};
	}
}
```

### Handling approvals on the client

```tsx
const { messages, sendMessage, addToolApprovalResponse } = useAgentChat({
	agent,
});

// In the render of a tool part:
if (part.state === "approval-requested") {
	return (
		<>
			<button
				onClick={() =>
					addToolApprovalResponse({ id: part.approval.id, approved: true })
				}
			>
				Approve
			</button>
			<button
				onClick={() =>
					addToolApprovalResponse({ id: part.approval.id, approved: false })
				}
			>
				Deny
			</button>
		</>
	);
}
```

### Message concurrency

```ts
import { Think } from "@cloudflare/think";
import type { MessageConcurrency } from "@cloudflare/think";

export class SearchAgent extends Think<Env> {
	override messageConcurrency: MessageConcurrency = "latest";
}
```

### Client tools over sub-agent RPC chat()

```ts
await child.chat(message, callback, {
	signal,
	clientTools: [
		{
			name: "get_user_timezone",
			description: "Get the caller's timezone",
			parameters: { type: "object" },
		},
	],
	onClientToolCall: async ({ toolName, input }) => {
		// Run the client tool wherever the parent can — return its output.
		return runClientTool(toolName, input);
	},
});
```

## Related

- [think-sub-agents-submissions.md](./think-sub-agents-submissions.md)
- [think-tools.md](./think-tools.md)
- [think-recovery.md](./think-recovery.md)
