---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Resuming, Listing and Managing Agents

Reattach to existing agents, list and fetch agents and runs, read billed usage, archive or delete cloud agents, and manage agent lifecycle (prewarm, dispatcher, local stores).

## Signature / Usage

```typescript
function Agent.resume(agentId: string, options?: Partial<AgentOptions>): Promise<SDKAgent>;
```

```typescript
await using agent = await Agent.resume("bc-abc123", {
  apiKey: process.env.CURSOR_API_KEY!,
});

const run = await agent.send("Also update the changelog");
await run.wait();
```

### Agent.list()

```typescript
function Agent.list(options?: ListAgentsOptions): Promise<ListResult<SDKAgentInfo>>;

type ListAgentsOptions = {
  limit?: number;
  cursor?: string;
} & (
  | { runtime?: undefined }
  | { runtime: "local"; cwd?: string; store?: LocalAgentStore }
  | {
      runtime: "cloud";
      prUrl?: string;
      includeArchived?: boolean;
      apiKey?: string;
    }
);
```

```typescript
const { items, nextCursor } = await Agent.list({
  runtime: "local",
  cwd: process.cwd(),
});
```

### Agent.get() / listRuns() / getRun() / cancelRun()

```typescript
function Agent.get(agentId: string, options?: GetAgentOptions): Promise<SDKAgentInfo>;

interface GetAgentOptions {
  cwd?: string;       // local routing
  apiKey?: string;    // cloud routing
  store?: LocalAgentStore;
}
```

```typescript
function Agent.listRuns(agentId: string, options?: ListRunsOptions): Promise<ListResult<Run>>;

type ListRunsOptions = {
  limit?: number;
  cursor?: string;
} & (
  | { runtime?: "local"; cwd?: string; store?: LocalAgentStore }
  | { runtime: "cloud"; apiKey?: string }
);
```

```typescript
function Agent.getRun(runId: string, options?: GetRunOptions): Promise<Run>;

type GetRunOptions =
  | { runtime?: "local"; cwd?: string; store?: LocalAgentStore }
  | { runtime: "cloud"; agentId: string; apiKey?: string };
```

```typescript
function Agent.cancelRun(runId: string, options?: GetRunOptions): Promise<void>;
```

### Agent.messages.list()

```typescript
Agent.messages.list(
  agentId: string,
  options?: GetAgentMessagesOptions
): Promise<AgentMessage[]>;

interface GetAgentMessagesOptions {
  limit?: number;
  offset?: number;
  runtime?: "local";
  cwd?: string;
  store?: LocalAgentStore;
}

interface AgentMessage {
  type: "user" | "assistant";
  uuid: string;
  agent_id: string;
  message: unknown;
}
```

### Agent.getUsage()

```typescript
agent.getUsage(options?: GetUsageOptions): Promise<AgentUsage>;
function Agent.getUsage(
  agentId: string,
  options?: GetUsageOptions & { apiKey?: string }
): Promise<AgentUsage>;

interface GetUsageOptions {
  runId?: string;
}

interface AgentUsage {
  usage: TokenUsage;   // total for the agent
  cost?: UsageCost;    // total for the agent
  runs: RunUsage[];
}

interface RunUsage {
  runId: string;
  usage: TokenUsage;
  cost?: UsageCost;
}

interface UsageCost {
  rawCostCents: number;   // undiscounted model token cost; 0 for request-priced usage
  chargedCents: number;   // amount charged, discounts and the Cursor Token Fee included
}
```

```typescript
const { usage, cost, runs } = await agent.getUsage();

console.log(`tokens: ${usage.totalTokens}`);
if (cost) {
  console.log(`charged: $${(cost.chargedCents / 100).toFixed(2)}`);
}
for (const run of runs) {
  console.log(run.runId, run.usage.totalTokens, run.cost?.chargedCents);
}
```

### Cloud Agent lifecycle

```typescript
function Agent.archive(agentId: string, options?: AgentOperationOptions): Promise<void>;
function Agent.unarchive(agentId: string, options?: AgentOperationOptions): Promise<void>;
function Agent.delete(agentId: string, options?: AgentOperationOptions): Promise<void>;

interface AgentOperationOptions {
  cwd?: string;
  apiKey?: string;
  store?: LocalAgentStore;
}
```

```typescript
await Agent.archive(agentId);     // soft-delete; transcript stays readable
await Agent.unarchive(agentId);   // restore an archived agent
await Agent.delete(agentId);      // permanent; subsequent reads return 404
```

### SDKAgentInfo

```typescript
type SDKAgentInfo = {
  agentId: string;
  name: string;
  summary: string;
  lastModified: number;
  status?: "running" | "finished" | "error";
  createdAt?: number;
  archived?: boolean;
} & (
  | { runtime?: undefined }
  | { runtime: "local"; cwd?: string }
  | {
      runtime: "cloud";
      env?: { type: "cloud" | "pool" | "machine"; name?: string };
      repos?: string[];
      metadata?: Record<string, string>;
    }
);
```

### Resource management

```typescript
await using agent = await Agent.create({ /* ... */ });
// disposed automatically when the block exits
```

```typescript
await agent[Symbol.asyncDispose]();
```

### Prewarm a local workspace

```typescript
import { createAgentPlatform } from "@cursor/sdk";

const platform = await createAgentPlatform();
const release = await platform.prewarmLocalWorkspace({
  apiKey: process.env.CURSOR_API_KEY!,
  local: { cwd: "/srv/checkout", settingSources: ["project"] },
});

// The first send() against this workspace starts immediately.

await release(); // on shutdown
```

### Dispatcher pattern

```typescript
import { Agent, type SDKAgent } from "@cursor/sdk";

const agents = new Map<string, SDKAgent>();

async function getAgent(key: string, savedId?: string): Promise<SDKAgent> {
  const existing = agents.get(key);
  if (existing) return existing;

  const agent = savedId
    ? await Agent.resume(savedId, {
        apiKey: process.env.CURSOR_API_KEY!,
      })
    : await Agent.create({
        apiKey: process.env.CURSOR_API_KEY!,
        model: { id: "composer-2.5" },
        local: { cwd: process.cwd() },
      });

  agents.set(key, agent);
  return agent;
}

async function handleMessage(key: string, prompt: string, savedId?: string) {
  const agent = await getAgent(key, savedId);
  const run = await agent.send(prompt);
  return run.wait();
}
```

### Local agent stores

```typescript
import { Agent, JsonlLocalAgentStore } from "@cursor/sdk";

const store = new JsonlLocalAgentStore("/var/lib/cursor-agents");

const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd(), store },
});
```

```typescript
import { Cursor, JsonlLocalAgentStore } from "@cursor/sdk";

Cursor.configure({ local: { store: new JsonlLocalAgentStore("/var/lib/cursor-agents") } });

// Later calls use the configured store unless they pass their own.
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd() },
});
```

```typescript
interface LocalAgentStore {
  readonly agents: LocalAgentStoreAgents;         // agent metadata rows
  readonly checkpoints: LocalAgentStoreCheckpoints; // content-addressed conversation blobs
  readonly runs: LocalAgentStoreRuns;             // run rows
  readonly runEvents: LocalAgentStoreRunEvents;   // append-only run event log
}
```

```typescript
import { composeLocalAgentStore } from "@cursor/sdk";

const store = composeLocalAgentStore({
  agents: myAgentsTable,
  checkpoints: myCheckpointBlobs,
  runs: myRunsTable,
  runEvents: myRunEventLog,
});
```

## Options / Props

| Store | Import | When to use |
| :--- | :--- | :--- |
| `SqliteLocalAgentStore` | `@cursor/sdk/sqlite` | On-disk SQLite under the workspace state root. |
| `JsonlLocalAgentStore` | `@cursor/sdk` | Portable newline-delimited JSON (NDJSON) files under a directory you choose. Easy to inspect, copy, and diff. |
| Custom `LocalAgentStore` | Your code | Persist to anything: in-memory, Redis, Postgres, or a hosted database. Implement the interface or compose substores. |

## Notes

- `Agent.resume()` auto-detects runtime from the ID prefix (`bc-` is cloud, anything else is local). `agent.model` is `undefined` on resume unless you pass `model` again. Inline `mcpServers` are not persisted across resume (they often carry secrets); pass them again or use file-based MCP config (`.cursor/mcp.json` + `local.settingSources`).
- List endpoints return `{ items, nextCursor? }` for cursor-based pagination. Cloud `getRun` requires the parent `agentId`. `Agent.messages.list()` returns stored user and assistant messages for a local agent.
- `getUsage`: cloud agents return a per-run breakdown; local agents a per-turn breakdown. Pass `runId` to restrict to one entry. Usage for local agents is enabled per account; until then `getUsage()` on a local agent returns `403 feature_unavailable`, thrown as an `UnknownAgentError` with `error.code === "feature_unavailable"`. For a cloud agent called without `runId`, `usage` and `cost` also count Task subagents and side chats, so they can exceed the sum of `runs`. With `runId`, `usage`, `cost`, and the run's entry also count subagent and side chat usage from when the run started until the agent's next run started. Cost includes discounts and can take a moment to settle; `cost` is absent until it does. `chargedCents` is `0` for plan-included, BYOK, and credit-grant usage. `run.usage` is the live token count for one run; `getUsage()` is the billed record.
- Cloud agents stay in your team's workspace until archived or deleted. `Agent.list({ runtime: "cloud" })` hides archived agents by default; pass `includeArchived: true`; filter by `prUrl` to find the agent that opened a PR.
- Always dispose agents: closing a local agent also stops the [background commands](./background-commands.md) its runs started, which otherwise keep running after each run ends. `agent.close()` starts disposal without awaiting; `agent.reload()` picks up filesystem config changes (hooks, project MCP, subagents) without disposing.
- Prewarming only helps sends whose workspace options match the `AgentOptions` you prewarmed with. Call the returned release function when the host shuts down.
- Conversation context: local agents persist conversation state in a checkpoint store (default on-disk SQLite); cloud agents persist state server-side. A new `Agent.create()` always starts a fresh agent; `Agent.prompt()` has no second turn.
- Cloud SSE streams retain backlog for a window after the run starts, so a dispatcher can call `run.stream()` from each subscriber without losing earlier events.
- The default store uses on-disk SQLite through `node:sqlite`; when that module is unavailable, `Agent.create()` throws a `ConfigurationError` instead of falling back. `local.store` applies to local agents only. Pass the same store instance on `Agent.resume()` and the local list/get APIs. `JsonlLocalAgentStore` writes `agents.ndjson`, `runs.ndjson`, `run_events.ndjson`, `checkpoints.ndjson`. Pass `store: null` to `Cursor.configure()` to clear a default.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-24)

## Related

- [Cursor namespace](./typescript-cursor-namespace.md)
- [Configuration reference](./typescript-config-reference.md)
- [Runs and sending messages](./typescript-runs.md)
