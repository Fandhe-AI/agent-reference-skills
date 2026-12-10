---
source: https://developers.cloudflare.com/agents/harnesses/think/sub-agents/, https://developers.cloudflare.com/agents/harnesses/think/programmatic-submissions/
---

# Think sub-agent RPC and programmatic turns

Think works as a sub-agent: `chat()` runs a full turn and streams events via a callback. `saveMessages()`, `continueLastTurn()`, and `abortRequest()` drive turns from server code; `submitMessages()` durably accepts a turn and returns before inference runs (webhooks, RPC callers).

## Signature / Usage

```ts
async chat(
	userMessage: string | UIMessage,
	callback: StreamCallback,
	options?: ChatOptions,
): Promise<void>

async saveMessages(
	messages:
		| UIMessage[]
		| ((current: UIMessage[]) => UIMessage[] | Promise<UIMessage[]>),
	options?: SaveMessagesOptions,
): Promise<SaveMessagesResult>

async submitMessages(
	messages: UIMessage[],
	options?: {
		submissionId?: string;
		idempotencyKey?: string;
		metadata?: Record<string, unknown>;
	},
): Promise<SubmitMessagesResult>
```

Parent calling a child (`getModel()` omitted in both classes; define as in the quick start):

```ts
import { Think } from "@cloudflare/think";

export class ParentAgent extends Think<Env> {
	async delegateToChild(task: string) {
		const child = await this.subAgent(ChildAgent, "child-1");

		const chunks: string[] = [];
		await child.chat(task, {
			onStart: (event) => {
				console.log("Child started:", event.requestId);
			},
			onEvent: (json) => {
				chunks.push(json);
			},
			onDone: () => {
				console.log("Child completed");
			},
			onError: (error) => {
				console.error("Child failed:", error);
			},
		});

		return chunks;
	}
}

export class ChildAgent extends Think<Env> {
	getSystemPrompt() {
		return "You are a research assistant. Analyze data and report findings.";
	}
}
```

## Options / Props

### `StreamCallback`

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `onStart(event)` | function | — | Before work starts; exposes the request id for cancellation. |
| `onEvent(json)` | function | — | Each chunk (JSON-serialized `UIMessageChunk`). |
| `onDone()` | function | — | Turn completed and assistant message persisted. |
| `onError(message)` | function | — | Error during the turn. |
| `onInterrupted()` | function (optional) | no-op | Attempt interrupted and a scheduled continuation in a later isolate owns the outcome (not done, not failed). |

### `ChatOptions` and `SaveMessagesResult`

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `signal` | `AbortSignal` | — | Cancel mid-stream (not across Workers RPC). |
| `status: "completed"` | `SaveMessagesResult` | — | Turn ran to completion. |
| `status: "error"` | `SaveMessagesResult` | — | Stream reported an error; `error` holds the message when available. |
| `status: "skipped"` | `SaveMessagesResult` | — | A clear landed before the turn was queued; `reason` is `"cleared"`. `continueLastTurn()` also returns it with `reason: "nothing-to-continue"` or `"awaiting-client"`. |
| `status: "aborted"` | `SaveMessagesResult` | — | A stop or a clear ended the turn before it completed; `reason` is `"stopped"`. A turn stopped while streaming keeps the assistant chunks streamed so far; a turn stopped while waiting, or ended by a clear, keeps nothing. |

### `submitMessages` options and statuses

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `submissionId` | `string` | — | If both given with `idempotencyKey`, they must identify the same submission or it throws. |
| `idempotencyKey` | `string` | — | External dedupe key; retry returns the existing submission with `accepted: false`. |
| `metadata` | `Record<string, unknown>` | — | Stored with the submission. |
| status `pending` | — | — | Accepted and waiting. |
| status `running` | — | — | Claimed and executing. |
| status `completed` | — | — | Turn completed. |
| status `aborted` | — | — | Cancelled. |
| status `skipped` | — | — | Turn state was reset before it finished. |
| status `error` | — | — | Execution failed or recovery was unsafe. |

## Notes

- Adapted from the official docs: the idempotency fence calls `inspectSubmission()` / `cancelSubmission()` with `submission`, a variable defined only in the preceding fence; it uses `first` so the fence stands on its own.
- `onInterrupted` matters because a recovering `chat()` RPC promise resolves cleanly while the isolate is alive; do not finalize the partial as success. A deploy or eviction kills the isolate first (caller sees a transport break).
- Tools belong to the child agent (its `getTools()`, extensions, MCP tools, or client tool schemas). Legacy `options.tools` on `chat()` warns and is ignored.
- A turn you cancel gets no `onDone` and no `onError`, whatever reason the abort carries (`controller.abort()`, `controller.abort("moved on")`, and `controller.abort(new Error("moved on"))` all end the turn `aborted`). The promise `chat()` returns resolves, and that is the signal the turn is over. A turn cancelled before it started, while it waited behind another turn, stores nothing, including the user message, and never calls the model. If the chat is cleared while the turn waits or streams, the callback gets `onError("The chat was cleared before the turn finished.")` and nothing of the turn is stored.
- `saveMessages()` returns `{ requestId, status, error?, reason? }`. An `aborted` result means something stopped the turn: `options.signal`, `chat-request-cancel`, `abortAllRequests()`, or a clear; no reply will follow. Think's `saveMessages()` and `continueLastTurn()` wait through chat recovery (think-recovery.md): a turn cut off by a stalled or dropped stream resolves when recovery finishes, `completed` or `error` if recovery gives up, never `aborted`. If the signal is already aborted when `saveMessages` is called, or aborts while the turn waits behind another turn, the turn does not start: nothing is stored, the model is not called, and `onChatResponse` does not run. A stop after the messages are stored and before the model is called leaves the messages in the transcript and also runs no `onChatResponse`; a stop after the reply finished changes nothing (`completed`).
- A sub-agent that declares scheduled tasks arms its own, and its root wakes it when one is due. For a schedule that runs once and fans out to many sub-agents, declare the task on the root and call each sub-agent from a handler. For a schedule per user, give each user their own Durable Object and declare the task there.
- `abortRequest(id, reason?)` stops the request `id`, the same as a client `chat-request-cancel` or `cancelChat(id)`: its turn if one is running or queued, and a chat recovery of it that is scheduled or running. `abortAllRequests()` stops every turn, running or queued; a turn that had not started ends `aborted`, stores nothing, and does not call the model. A stop ends the turn `aborted` whatever `reason` is: the model call, or a hook that waits on the turn's `abortSignal`, fails with that reason, and that failure is the stop, not an error (`onChatError` is not called and clients get no error frame).
- `cancelSubmission()` reports its `outcome`: `cancelled` (the submission is now `aborted`; `previousStatus` is `pending` when removed before its turn started, or `running` when its turn was claimed and signaled to abort; `messagesApplied` says whether any of its messages reached the conversation; `submission` holds the new state), `already_terminal` (`submission` holds its final state, unchanged), or `not_found`. A `running` cancellation stops the turn, but work a tool had already started, such as an external request, may still finish.
- Once the turn persists its assistant message, the inspection carries that message's ID as `messageId`, so a caller that admitted the turn by submission ID can find the exact message it wrote.
- `waitForSubmission(submissionId, { timeoutMs? })` resolves once the submission reaches `completed`, `aborted`, `skipped`, or `error`, after `onSubmissionStatus` has run for it; it returns immediately for a finished submission and `null` for an unknown ID. An `error` status resolves rather than rejects. With `timeoutMs`, it returns the submission as it is when the time runs out (still `pending` or `running`), or `null` if deleted. The wait is held in the agent's memory, so it rejects if the agent restarts; the submission is durable, so call it again. Do not call it from `onSubmissionStatus` (the submission settles only after that hook returns, so the call throws), nor from inside one of this agent's running turns, such as a tool's `execute`, for a submission that has not finished.
- Submissions: if the chat is cleared or turn state is reset, every submission that has not finished is marked `skipped`. If the isolate resets while one submission runs and others are pending, the running one's turn is recovered first, then the pending submissions run in order, each with its own reply, and a submission accepted after the reset runs after them. A restart that cuts off `onSubmissionStatus` for a finished submission runs it again for that status, so write the hook so that a repeat is harmless; the workflow event of a workflow submission is sent once either way.
- Source inconsistency: the declaring-sub-agent statement in this page conflicts with `getScheduledTasksScope()` defaulting to `"root"` in think-configuration.md. Both are kept verbatim; per the configuration table, sub-agents arm declared tasks only when `getScheduledTasksScope()` returns `"all"`.
- Source: https://developers.cloudflare.com/agents/harnesses/think/sub-agents/ and https://developers.cloudflare.com/agents/harnesses/think/programmatic-submissions/ (cloudflare-docs production 9849621, fetched 2026-12-09)
- Cancel across a sub-agent boundary with `onStart` + `child.cancelChat(requestId, reason?)` (a no-op if completed or unknown; partial assistant message is still persisted). `AbortSignal` cannot cross Durable Object RPC boundaries and is not persisted across hibernation; pass `options.signal` only from inside the DO that starts the turn.
- `saveMessages` function form runs with the latest messages when the turn actually starts. `continueLastTurn(body?, options?)` (protected) resumes the last assistant turn without injecting a new user message: a direct call persists the new response as a separate assistant message after the last one ("generate more" or self-correction), whereas recovery continuations (after an eviction, deploy, or stream stall) stream into the interrupted assistant message and keep its ID and parts. It returns `status: "skipped"` with `reason: "nothing-to-continue"` if the last message is not an assistant message, and `reason: "awaiting-client"` if the reply still waits on a client for a tool result or an approval (nothing changes; the client's answer starts the continuation). `abortRequest(requestId, reason?)` and `abortAllRequests()` (protected) cancel in-flight turns; prefer `SaveMessagesOptions.signal`.
- `submitMessages` accepts only serializable `UIMessage[]` (at least one), not the function form. Submissions go to a ledger first; messages are appended to the Session only when the submission starts, preserving FIFO. Cancelling before application means the messages are not persisted. Clearing the chat or resetting turn state marks pending submissions `skipped`. Use `cancelSubmission` for durable cancellation across RPC boundaries.
- Use Workflows for multi-step orchestration, per-step retries, long waits, external events, and human approvals (see think-scheduled-tasks-workflows.md). Declarative scheduled prompt tasks use the same durable submission path.
- Anyone who can reach your Worker or Durable Object RPC can start turns that spend model budget: authenticate webhook callers before calling `submitMessages()` and derive `idempotencyKey` from a verified event id.
- Distinction: `subAgent()`, `abortSubAgent()`, `deleteSubAgent()` are base `Agent` methods in the sibling agent-class category; Workers RPC itself belongs to `cloudflare-workers`.

### saveMessages

```ts
await this.saveMessages([
	{
		id: crypto.randomUUID(),
		role: "user",
		parts: [{ type: "text", text: "Time for your daily summary." }],
	},
]);

await this.saveMessages((current) => [
	...current,
	{
		id: crypto.randomUUID(),
		role: "user",
		parts: [{ type: "text", text: "Continue your analysis." }],
	},
]);
```

Chaining from `onChatResponse` (`needsFollowUp` is your own method):

```ts
async onChatResponse(result: ChatResponseResult) {
	if (result.status === "completed" && this.needsFollowUp(result.message)) {
		await this.saveMessages([{
			id: crypto.randomUUID(),
			role: "user",
			parts: [{ type: "text", text: "Now summarize what you found." }],
		}]);
	}
}
```

### Cancelling a sub-agent turn

```ts
let requestId: string | undefined;

const callback: StreamCallback = {
	onStart(event) {
		requestId = event.requestId;
	},
	onEvent(json) {
		// Forward stream chunks.
	},
	onDone() {},
	onError(error) {
		console.error(error);
	},
};

const turn = child.chat("Long analysis task", callback);

// Later, from another RPC call or failure handler:
if (requestId) {
	await child.cancelChat(requestId, "client disconnected");
}

await turn;
```

Without RPC separation:

```ts
const controller = new AbortController();
setTimeout(() => controller.abort(), 30_000);

await child.chat("Long analysis task", callback, {
	signal: controller.signal,
});
```

### submitMessages, idempotency, inspection

```ts
const submission = await this.submitMessages(
	[
		{
			id: crypto.randomUUID(),
			role: "user",
			parts: [{ type: "text", text: "Process webhook event 123" }],
		},
	],
	{ idempotencyKey: "webhook-event-123" },
);

return Response.json({
	submissionId: submission.submissionId,
	status: submission.status,
	accepted: submission.accepted,
});
```

Adapted (not in the official docs): the inspection calls use `first.submissionId` from this fence instead of the `submission` variable of the previous fence. See Notes.

```ts
const first = await this.submitMessages(messages, {
	idempotencyKey: payload.id,
});

const retry = await this.submitMessages(messages, {
	idempotencyKey: payload.id,
});

console.log(first.submissionId === retry.submissionId); // true
console.log(retry.accepted); // false

const current = await this.inspectSubmission(first.submissionId);

const active = await this.listSubmissions({
	status: ["pending", "running"],
});

await this.cancelSubmission(first.submissionId, "No longer needed");

await this.deleteSubmissions({
	status: ["completed", "error", "aborted"],
	completedBefore: new Date(Date.now() - 7 * 24 * 60 * 60 * 1000),
});
```

## Related

- [think-overview.md](./think-overview.md)
- [think-recovery.md](./think-recovery.md)
- [think-scheduled-tasks-workflows.md](./think-scheduled-tasks-workflows.md)
- [think-client-tools.md](./think-client-tools.md)
