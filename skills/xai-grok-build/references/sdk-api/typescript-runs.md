---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Runs and Sending Messages

Each `agent.send()` returns a `Run`. The agent retains conversation context across runs; the run is the unit of work for one prompt.

## Signature / Usage

```typescript
type RunStatus = "running" | "finished" | "error" | "cancelled";
type RunOperation = "stream" | "wait" | "cancel" | "conversation";
type SteerAckOutcome = "complete_delivered" | "revert_to_followup";

interface Run {
  readonly id: string;
  readonly requestId?: string;
  readonly agentId: string;
  readonly status: RunStatus;
  readonly result?: string;
  readonly error?: RunError;
  readonly model?: ModelSelection;
  readonly durationMs?: number;
  readonly usage?: TokenUsage;
  readonly git?: RunGitInfo;
  readonly createdAt?: number;

  stream(): AsyncGenerator<SDKMessage, void>;
  wait(): Promise<RunResult>;
  cancel(): Promise<void>;
  steer?(text: string): Promise<SteerAckOutcome>;
  conversation(): Promise<ConversationTurn[]>;

  supports(operation: RunOperation): boolean;
  unsupportedReason(operation: RunOperation): string | undefined;
  onDidChangeStatus(listener: (status: RunStatus) => void): () => void;
}

interface RunGitInfo {
  branches: Array<{ repoUrl: string; branch?: string; prUrl?: string }>;
}

interface RunError {
  message: string;
  code?: string;
}

interface TokenUsage {
  inputTokens: number;
  outputTokens: number;
  cacheReadTokens: number;
  cacheWriteTokens: number;
  totalTokens: number;
  reasoningTokens?: number;
}

interface RunResult {
  id: string;
  requestId?: string;
  status: "finished" | "error" | "cancelled";
  result?: string;
  error?: RunError;
  model?: ModelSelection;
  durationMs?: number;
  usage?: TokenUsage;
  git?: RunGitInfo;
}
```

### Streaming

```typescript
const run = await agent.send("Find the bug in src/auth.ts");

for await (const event of run.stream()) {
  switch (event.type) {
    case "assistant":
      for (const block of event.message.content) {
        if (block.type === "text") process.stdout.write(block.text);
      }
      break;
    case "thinking":
      process.stdout.write(event.text);
      break;
    case "tool_call":
      console.log(`[tool] ${event.name}: ${event.status}`);
      break;
    case "status":
      console.log(`[status] ${event.status}`);
      break;
  }
}

// Follow-up on the same agent. Conversation state from the previous
// run is loaded automatically.
const run2 = await agent.send("Fix it and add a regression test");
await run2.wait();
```

```typescript
const run = await agent.send({
  text: "What's in this screenshot?",
  images: [{ data: base64Png, mimeType: "image/png" }],
});
```

### Waiting without streaming

```typescript
const result = await run.wait();

console.log(result.status);      // "finished" | "error" | "cancelled"
console.log(result.result);      // final assistant text, if any
console.log(result.error);       // { message, code? } when the run failed
console.log(result.model);       // resolved ModelSelection used for this run
console.log(result.durationMs);
console.log(result.usage);       // cumulative TokenUsage, or undefined if unavailable
console.log(result.git);         // { branches: [{ repoUrl, branch?, prUrl? }] } on cloud
```

```typescript
const result = await run.wait();
const finalText = result.result ?? "";

const turns = await run.conversation();
const lastAssistant = turns
  .flatMap((t) => (t.type === "agentConversationTurn" ? t.turn.steps : []))
  .filter((s) => s.type === "assistantMessage")
  .at(-1);

console.log(lastAssistant?.message.text);
```

### Cancelling a run

```typescript
await run.cancel();
```

### Steering a run in flight

```typescript
const run = await agent.send("Migrate the auth module to the new session API");

const outcome = await run.steer?.("Skip the admin routes for now");
if (outcome !== "complete_delivered") {
  await run.wait();
  await agent.send("Skip the admin routes for now");
}
```

### Reading run state

```typescript
console.log(run.status);  // "running" | "finished" | "error" | "cancelled"

const stop = run.onDidChangeStatus((status) => {
  console.log(`status changed to ${status}`);
});
// Call `stop()` to remove the listener.

// Structured per-turn view of the conversation accumulated in this run
const turns = await run.conversation();
```

### Token usage

```typescript
const result = await run.wait();

if (result.usage) {
  console.log(`total: ${result.usage.totalTokens}`);
  console.log(`in: ${result.usage.inputTokens}, out: ${result.usage.outputTokens}`);
  console.log(
    `cache read/write: ${result.usage.cacheReadTokens}/${result.usage.cacheWriteTokens}`
  );
} else {
  console.log("no usage reported for this run");
}
```

```typescript
for await (const event of run.stream()) {
  if (event.type === "usage") {
    console.log(`turn used ${event.usage.totalTokens} tokens`);
  }
}
```

### Run correlation with requestId

```typescript
const run = await agent.send("Audit the auth middleware");
console.log(run.requestId); // e.g. "6e0d261c-86a2-4383-89f0-9162c1c10662"

const result = await run.wait();
logger.info({ requestId: result.requestId }, "run finished");
```

### Per-run model override

```typescript
const run = await agent.send("Plan the refactor", {
  model: { id: "composer-2.5", params: [{ id: "fast", value: "true" }] },
});

console.log(agent.model);  // updated to the override after the send succeeds
```

### Per-run environment variables

```typescript
const run = await agent.send("Deploy the preview environment", {
  cloud: {
    envVars: {
      DEPLOY_TOKEN: await mintShortLivedToken(),
    },
  },
});
```

### Conversation mode

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  mode: "plan",
  cloud: {
    repos: [{ url: "https://github.com/your-org/your-repo" }],
  },
});

await (await agent.send("Design the auth refactor")).wait();
await (await agent.send("Looks good, start building", { mode: "agent" })).wait();
```

### Streaming raw deltas

```typescript
const run = await agent.send("Refactor the utils module", {
  onDelta: ({ update }) => {
    if (update.type === "text-delta") process.stdout.write(update.text);
    if (update.type === "thinking-delta") process.stdout.write(update.text);
  },
  onStep: ({ step }) => {
    console.log(`[step] ${step.type}`);
  },
});
```

## Options / Props

### Per-send options

| Property | Type | Description |
| :--- | :--- | :--- |
| `model` | `ModelSelection` | Per-send model override. If omitted, uses `agent.model`. Sticky: a successful send updates `agent.model`. |
| `mode` | `"agent" \| "plan"` | Per-send conversation mode override. If omitted on follow-ups, keeps the conversation's current mode. |
| `mcpServers` | `Record<string, McpServerConfig>` | Inline MCP server definitions. Fully replaces creation-time servers for this run. |
| `onStep` | `(args: { step }) => void \| Promise<void>` | Callback after each completed conversation step (text, thinking, or tool batch). |
| `onDelta` | `(args: { update }) => void \| Promise<void>` | Callback per raw `InteractionUpdate`. |
| `idempotencyKey` | `string` | Optional client-generated idempotency key for the send. |
| `cloud.envVars` | `Record<string, string>` | Cloud agents only. Per-run environment variables injected for this run and removed when it finishes. Overrides agent-scoped `cloud.envVars` by name for this run only. |
| `local.force` | `boolean` | Local agents only. Defaults to `false`. Expire a stuck active run before starting this message. Cloud returns `409 agent_busy` server-side, so no equivalent is needed. |
| `local.customTools` | `Record<string, SDKCustomTool>` | Local agents only. Custom tools for this run. Replaces the agent's creation-time `local.customTools` for that run. |

### TokenUsage fields

| Field | Description |
| :--- | :--- |
| `inputTokens` | Prompt tokens sent to the model. |
| `outputTokens` | Tokens generated by the model. |
| `cacheReadTokens` | Tokens served from the prompt cache. |
| `cacheWriteTokens` | Tokens written to the prompt cache. |
| `totalTokens` | `inputTokens + outputTokens + cacheReadTokens + cacheWriteTokens`. Excludes `reasoningTokens`. |
| `reasoningTokens` | Reasoning tokens, a subset of `outputTokens`. Omitted when the model or runtime didn't report it. |

## Notes

- The final assistant text is on `result.result` as a string; there is no `text`, `message`, `messages`, or `content` field. Use `run.conversation()` for the per-step transcript.
- Cancel is supported on running local and cloud runs and is a no-op if the run already finished. Status moves to `"cancelled"`, in-flight tool calls stop, partial output stays on the Run object. On a local agent, cancelling a run doesn't stop the [background commands](./background-commands.md) it started.
- `run.steer(text)` injects a message into the already-running turn. `complete_delivered` means the turn has the message; `revert_to_followup` means deliver it with `agent.send()` after the run. Local runs only: cloud runs and detached local handles expose `steer` but always resolve `revert_to_followup`. Steering works while a foreground subagent is running (the subagent moves to the background). `steer` is optional on `Run` and isn't a `RunOperation`; check `run.steer` before calling it.
- `run.usage` / `result.usage` are cumulative across turns and `undefined` when no turn reported usage. Per-turn numbers arrive as the `usage` stream event. Token counts say nothing about cost; use `agent.getUsage()` for billed usage.
- `requestId` is a platform-generated UUID per `agent.send()`; it round-trips through the in-memory, SQLite, and JSONL local stores and is set on cloud runs when the backend returns one.
- Per-run model overrides are sticky; `run.model` and `result.model` are immutable once the run starts.
- Per-run `cloud.envVars` are removed from the VM when the run finishes. A run-scoped variable with the same name as an agent-scoped one wins for that run only. They work on the first send too (not persisted on the agent), are encrypted at rest, names can't start with `CURSOR_`, and are not available for agents running against public repositories. For local agents, set variables on the process before calling `send()`.
- Conversation mode: set `mode` on `Agent.create()` to seed the first run; on follow-ups omit it to keep the current mode.
- `onDelta` / `onStep` callbacks are awaited before the next update is processed, so you can apply backpressure.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-24)

## Related

- [Stream events, interaction updates, conversation types](./typescript-stream-events.md)
- [Creating agents](./typescript-create-agent.md)
- [Resuming and managing agents](./typescript-agent-management.md)
- [Errors](./typescript-errors.md)
