---
source: https://developers.cloudflare.com/agents/agent-class/agent-tools/
---

# Agents as tools (agentTool / runAgentTool)

Run Think or `AIChatAgent` sub-agents as retained, streaming tools. The child is a real sub-agent with its own storage and messages; the parent keeps a run registry so clients can render, replay and clean up child timelines.

## Signature / Usage

```ts
import { Think } from "@cloudflare/think";
import { agentTool } from "agents/agent-tools";
import { z } from "zod";

export class Researcher extends Think<Env> {
	getSystemPrompt() {
		return "Research the user's topic and end with a concise summary.";
	}
}

export class Assistant extends Think<Env> {
	getTools() {
		return {
			research: agentTool(Researcher, {
				description: "Research one topic in depth.",
				displayName: "Researcher",
				inputSchema: z.object({
					query: z.string().min(3),
				}),
			}),
		};
	}
}
```

Valibot or another schema library: `agentTool()` accepts the AI SDK's flexible schema format for `inputSchema`. For Valibot, wrap the schema with `valibotSchema()` from `@ai-sdk/valibot` so the AI SDK receives both runtime validation and the JSON Schema the model needs. Use `@ai-sdk/valibot` v2 with AI SDK 6 and v3 with AI SDK 7. Both require the `valibot` and `@valibot/to-json-schema` peer dependencies:

```ts
import { valibotSchema } from "@ai-sdk/valibot";
import { agentTool } from "agents/agent-tools";
import * as v from "valibot";

const researchInput = valibotSchema(
	v.object({
		query: v.pipe(v.string(), v.minLength(3)),
	}),
);

const research = agentTool(Researcher, {
	description: "Research one topic in depth.",
	inputSchema: researchInput,
});
```

You can also provide a Zod schema, a Standard JSON Schema-compatible schema, or a raw JSON Schema wrapped with `jsonSchema()` from `ai`. A validation-only Standard Schema is not enough, because it does not provide the JSON Schema sent to the model.

Imperative:

```ts
const [a, b] = await Promise.allSettled([
	this.runAgentTool(Researcher, {
		input: { query: "HTTP/3" },
		parentToolCallId: toolCallId,
		displayOrder: 0,
	}),
	this.runAgentTool(Researcher, {
		input: { query: "gRPC" },
		parentToolCallId: toolCallId,
		displayOrder: 1,
	}),
]);
```

Failure shape returned instead of an empty success:

```ts
type AgentToolFailure = {
	ok: false;
	status: "error" | "aborted" | "interrupted";
	error: string; // human-readable, safe to surface
	retryable: boolean;
	// Present only when `status` is "interrupted":
	reason?: AgentToolInterruptedReason;
	childStillRunning?: boolean;
};

type AgentToolInterruptedReason =
	| "no-progress"
	| "window-exceeded"
	| "not-tailable"
	| "inspect-timeout"
	| "inspect-failed"
	| "recovery-deadline"
	| "budget-exceeded";
```

Detached runs:

```ts
export class Importer extends Think<Env> {
	async startImport(input: ImportInput) {
		const { runId } = await this.runAgentTool(ImportAgent, {
			input,
			detached: { onFinish: "onImportDone", maxBudgetMs: 60 * 60 * 1000 },
		});
		return runId;
	}

	// Fires once, even if the Durable Object was evicted and rehydrated while the
	// child ran. Referenced by METHOD NAME (like schedule()) — never a closure,
	// which cannot survive eviction.
	async onImportDone(run: AgentToolRunInfo, result: AgentToolLifecycleResult) {
		switch (result.status) {
			case "completed":
				await this.markImportReady(run.runId, result.summary);
				break;
			case "error":
				await this.markImportFailed(run.runId, result.error);
				break;
			case "interrupted":
				// reason "budget-exceeded" ⇒ the run hit its maxBudgetMs ceiling.
				// interrupted is soft: a child that finishes anyway re-fires this
				// hook with "completed", so make the handler idempotent.
				break;
		}
	}
}
```

```ts
await this.runAgentTool(ResearchAgent, { input, detached: { notify: true } });
await this.cancelAgentTool(runId); // idempotent; delivers onFinish "aborted"
```

Deliver only progress and the final result (no live child text):

```ts
export class Assistant extends Think<Env> {
	async runResearch() {
		const result = await this.runAgentTool(ResearchAgent, {
			input: { query: "Durable Objects" },
			eventDelivery: "terminal",
		});
		return result;
	}
}
```

Progress and milestones (chat agents only):

```ts
reportProgress<T>(
	progress: {
		fraction?: number; // 0..1 — drives a progress bar
		message?: string; // human-readable status line
		phase?: string; // coarse phase label, e.g. "ingesting"
		milestone?: string; // present ⇒ a durable milestone
		data?: T; // app-specific payload; live-only unless persisted
	},
	options?: { persist?: boolean },
): Promise<void>;
```

React and gating:

Adapted (not in the official docs): `useAgentChat()` messages are AI SDK `UIMessage`s, whose tool parts have type `tool-<name>` or `dynamic-tool`, never `"tool-call"`; the check below uses `isToolUIPart`.

```tsx
import { isToolUIPart } from "ai";
import { useAgent, useAgentToolEvents } from "agents/react";
import { useAgentChat } from "@cloudflare/ai-chat/react";

const agent = useAgent({ agent: "Assistant", name: userId });
const { messages } = useAgentChat({ agent });
const agentTools = useAgentToolEvents({ agent });

for (const message of messages) {
	for (const part of message.parts) {
		if (isToolUIPart(part)) {
			const runs = agentTools.getRunsForToolCall(part.toolCallId);
			// Render the child runs beside this tool call.
		}
	}
}
```

```ts
override async onBeforeSubAgent(_request, child) {
	if (!this.hasAgentToolRun(child.className, child.name)) {
		return new Response("Not found", { status: 404 });
	}
}
```

```ts
await this.clearAgentToolRuns();
await this.clearAgentToolRuns({
	status: ["completed", "error", "aborted", "interrupted"],
});
await this.clearAgentToolRuns({ olderThan: Date.now() - 7 * 24 * 60 * 60_000 });
```

## Options / Props

`runAgentTool(ChildClass, options)`:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `input` | — | — | Input passed to the child |
| `runId` | `string` | — | Idempotency key; the same `runId` never starts a duplicate child turn |
| `parentToolCallId` | `string` | — | Groups sibling runs under a parent tool call |
| `displayOrder` | `number` | — | Ordering among siblings |
| `eventDelivery` | `"terminal"` | all chunks | By default the parent forwards every chunk of the child's stream to its clients and the child broadcasts the same chunks to its own connections. `"terminal"` keeps only `started`, progress, milestone and terminal events (see Notes). Detached runs accept it too |
| `detached` | `true` or object | — | Return a handle immediately instead of awaiting terminal. Object keys: `onFinish` (method name), `maxBudgetMs`, `noProgressBudgetMs`, `notify` (`true` or `{ source }`), `onMilestones` (names array or `{ names, mode: "narrate" or "react" }`) |

Detached result: `{ runId, agentType, status: "running" | "error" }` (`error` only if dispatch was rejected).

Static options / hooks:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `detachedMaxBudgetMs` | static option | 24 h | Absolute ceiling for a detached run |
| `detachedNoProgressBudgetMs` | static option | 1 hour | Give-up window for a silent detached run, counted from the child's latest progress report or milestone, or from the start of the run if it has not reported yet; the run ends `interrupted` with `reason: "no-progress"` and the parent cancels the child. `0` or `Infinity` disables per run via `noProgressBudgetMs` |
| `agentToolReattachNoProgressTimeoutMs` | static option | `120000` | Parent wait with no forward progress before giving up on re-attach; an awaited `runAgentTool()` also inspects the run once per this interval |
| `agentToolReattachMaxWindowMs` | static option | `Infinity` | Optional hard wall-clock ceiling on a re-attach |
| `maxConcurrentAgentTools` | static option | — | Concurrent agent-tool slot cap (value not stated in the source) |
| `formatAgentToolInput(input, request)` | method | — | `AIChatAgent` child: builds the user message from tool input |
| `getAgentToolOutput(runId)` / `getAgentToolSummary(runId, output)` | method | — | Think child: structured output and display summary |
| `formatDetachedCompletion(run, result)` / `formatDetachedMilestone(run, milestone)` | method | — | Customize injected chat text; return `""` to suppress |
| `onProgress(run, progress)` | method | — | Parent hook for child progress (best effort, not durable) |
| `cancelAgentTool(runId)` | method | — | Cancel a detached run |
| `hasAgentToolRun(className, name)` | method | — | Registry check for gating |
| `clearAgentToolRuns({ status, olderThan })` | method | — | Delete retained runs; cancels still-running children first |

## Notes

- Adapted from the official docs: the React example matches tool parts with `isToolUIPart(part)` from `ai` (true for `tool-<name>` and `dynamic-tool` parts, both carrying `toolCallId`) instead of `part.type === "tool-call"`, which is a model-level stream part and never appears in `UIMessage.parts`.
- Supports `@cloudflare/think` agents and `AIChatAgent` subclasses. `AIChatAgent` children run headlessly through `saveMessages()`, so use server-side tools; browser client tools are unavailable during an agent-tool turn.
- `retryable` is `true` only for `interrupted` runs. Branch on `reason` and `childStillRunning` rather than the `error` prose. Both are mirrored onto `agent-tool-event` frames and `useAgentToolEvents()` state.
- Detached completion is exactly-once on the happy path and at-least-once under a crash: `onFinish` handlers must be idempotent. A detached run does not inherit the spawning turn's signal. `interrupted` is soft: a late child completion re-fires `onFinish` with `completed`.
- `inspectAgentToolRun(runId)` returning `null` means "no record yet", not failure; callers and the framework's own checks treat it as "not terminal, keep watching within budget". Only a non-`null` inspection with a terminal `status` finalizes a run.
- Detached delivery: while the isolate is alive, the parent follows the child's stream and delivers as soon as it ends; after an eviction the run checks on the child on a cadence that starts at 5 seconds and rises to 2 minutes.
- Child run statuses: `running` until `completed` (the turn finished; `output` and `summary` set), `aborted` (the parent canceled via `cancelAgentTool()` or its `signal`, or the turn was stopped on the child by a client canceling its request, `abortRequest()`, `abortAllRequests()` or, for `Think`, `cancelChat()`; the reason, when given, is in `error`) or `error` (the turn failed, its stream reported an error, the chat was cleared under it, or it was interrupted and could not be recovered). The first one to happen is recorded. A run whose reply is cut off while chat recovery can still finish it stays `running` and takes the status of the recovered turn; a stop that lands while it waits for recovery ends it `aborted` and cancels the recovery.
- When the child's isolate resets under an awaited `runAgentTool()`, the parent reconnects (waking the child), waits for chat recovery and returns the run's own status, the same one `inspectAgentToolRun()` returns. It stops waiting with `interrupted` / `reason: "no-progress"` / `childStillRunning: true` when the child forwards nothing for `agentToolReattachNoProgressTimeoutMs`; with `interrupted` / `reason: "window-exceeded"` (child canceled) when `agentToolReattachMaxWindowMs` runs out; and with `error` when the child cannot recover the turn (chat recovery off or attempts used up), the reset landed before the turn was under way (nothing stored; for a turn still waiting the error text says to run it again), the child's isolate went away under the call that starts the run and the child has no such run, or the child cannot be reached or inspected. If the parent's own isolate resets, its recovery re-attaches on its next start. `interrupted` is not the outcome: a later `runAgentTool()` with the same `runId` re-attaches and collects the result.
- `startAgentToolRun(input, { runId, signal })` on a child takes an `AbortSignal`; aborting it cancels the run like `cancelAgentToolRun(runId, reason)`. An `AbortSignal` does not cross a Durable Object RPC call, so `signal` works only for a caller in the same isolate; a parent that reaches the child over RPC cancels with `cancelAgentToolRun()`.
- A detached-run notification is a message in the chat. If it lands while a client tool call is waiting on its result, the result is still stored when it arrives, but the reply that asked for it is not continued; the model reads it on the next turn and the agent emits `chat:continuation:dropped` with `reason: "moved_on"` (see [diagnostics-channels.md](../runtime/diagnostics-channels.md)).
- `eventDelivery: "terminal"`: the run still produces `started`, progress, milestone and terminal (`finished`, `error`, `aborted`, `interrupted`) events, and the result, summary and output are unchanged. Ordinary child chunks are not forwarded to the parent's clients, not replayed on reconnect and not broadcast by the child. The child still stores its conversation, so `getAgentToolChunks()` keeps working; a client that drills in sees the stored conversation on connect and the final messages at the end, but no live text. Use the default for runs users watch.
- When a page connects, the parent sends it each run again (that it started, the chunks its child stored, how it ended) after the connection is open. For runs that are over, one connect receives at most 10,000 stored chunks in all, newest run first; a run whose chunks do not fit is shown with its status and summary, without streamed text and milestones, and after three runs that did not fit, older runs are shown the same way. Nothing is deleted: read those chunks with `getAgentToolChunks()` on the child, which returns one page per call (at most 16 MiB of chunk bodies, always at least one chunk); pass the `sequence` of the last chunk as `afterSequence` and repeat until a call returns no chunks. A run that is still running is always sent in full.
- `reportProgress()` is a no-op (dev warning) on the base `Agent` and outside an active run. Ephemeral progress rides a transient `data-agent-progress` part with coalescing; naming a `milestone` persists a `data-agent-milestone` part with a monotonic `sequence`. `data` is live-only unless `{ persist: true }`.
- Use `subAgent(...).chat()` when you want direct streaming RPC and own forwarding/replay; use `agentTool()`/`runAgentTool()` for retained runs, replay and UI drill-in.
- Drill in with `useAgent({ agent, name, sub: [{ agent: "Researcher", name: runId }] })`; gate external access with `onBeforeSubAgent` so guessed run IDs cannot spawn child facets.
- Observability channel `agentTool` (raw `diagnostics_channel` name `agents:agent_tool`), event `agent_tool:recovery:row`.
- Placeholders in snippets (`ImportInput`, `markImportReady`, `userId`, `toolCallId`) are defined elsewhere in the application.
- Think harness docs: [think-overview.md](../harnesses/think-overview.md).
- Source: https://developers.cloudflare.com/agents/agent-class/agent-tools/ (cloudflare-docs production 9849621, fetched 2026-12-09)

## Related

- [Sub-agents](./sub-agents.md)
- [Chat agents](./chat-agents.md)
- [Client SDK](./client-sdk.md)
