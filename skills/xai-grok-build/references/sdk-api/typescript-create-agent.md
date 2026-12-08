---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Creating Agents

`Agent.create()` validates options and returns a handle immediately. Pass either `local` or `cloud` to pick a runtime.

## Signature / Usage

```typescript
function Agent.create(options: AgentOptions): Promise<SDKAgent>;
```

```typescript
// Local agent
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: "/path/to/repo" },
});

// Cloud agent
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  cloud: {
    repos: [{ url: "https://github.com/your-org/your-repo", startingRef: "main" }],
    autoCreatePR: true,
  },
});
```

### No-repo cloud agents

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  cloud: { repos: [] },
});

const run = await agent.send(
  "Research the top 3 TypeScript testing frameworks and summarize."
);
console.log((await run.wait()).result);
```

### Session environment variables

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  cloud: {
    repos: [{ url: "https://github.com/your-org/your-repo" }],
    envVars: {
      STAGING_API_TOKEN: process.env.STAGING_API_TOKEN!,
    },
  },
});
```

### Agent metadata

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  cloud: {
    repos: [{ url: "https://github.com/your-org/your-repo" }],
    metadata: {
      end_user_id: "user-123",
      ticket_id: "ENG-456",
    },
  },
});
```

### Model parameters

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: {
    id: "composer-2.5",
    params: [{ id: "fast", value: "true" }],
  },
  local: { cwd: process.cwd() },
});
```

### Replacing the system prompt

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  systemPrompt:
    "You are a release manager. Only edit CHANGELOG.md, and answer in one paragraph.",
  local: { cwd: process.cwd() },
});
```

### SDKAgent

```typescript
interface SDKAgent {
  readonly agentId: string;
  readonly model: ModelSelection | undefined;

  send(message: string | SDKUserMessage, options?: SendOptions): Promise<Run>;
  close(): void;
  reload(): Promise<void>;
  [Symbol.asyncDispose](): Promise<void>;

  listArtifacts(): Promise<SDKArtifact[]>;
  downloadArtifact(path: string): Promise<Buffer>;
  getUsage(options?: GetUsageOptions): Promise<AgentUsage>;
}
```

### Agent.prompt()

```typescript
function Agent.prompt(message: string, options?: AgentOptions): Promise<RunResult>;
```

```typescript
const result = await Agent.prompt("What does the auth middleware do?", {
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd() },
});
```

## Options / Props

### SDKAgent members

| Member | Description |
| :--- | :--- |
| `agentId` | Stable agent identifier. `agent-<uuid>` for local, `bc-<uuid>` for cloud. |
| `model` | Current model selection. Updates after every successful `send(message, { model })`. `undefined` until something sets it (including resumed agents whose caller did not pass `model`). |
| `send` | Start a new run with the given prompt. Returns a `Run` handle. |
| `close` | Begin disposal without awaiting. Fire-and-forget. |
| `reload` | Re-read filesystem config (hooks, project MCP, subagents) without disposing. |
| `[Symbol.asyncDispose]` | Async disposal. Pair with `await using` for automatic cleanup. |
| `listArtifacts` | List files produced by the agent (cloud only; local returns empty). |
| `downloadArtifact` | Download a file by path (cloud only; local throws). |
| `getUsage` | Fetch billed token usage and dollar cost for the agent. Local agents need usage access enabled per account. |

## Notes

- `agent.agentId` is populated immediately. Local agents get an `agent-<uuid>` ID; cloud agents get a `bc-<uuid>` ID.
- Cloud agents started by the SDK are filtered out of the default agent list. To view them in Grok Build Web or the Agents Window, click **Filter > Source > SDK**.
- No-repo cloud agents: pass `cloud` with an empty `repos` list, or omit `repos` entirely. Omitting `cloud` selects the local runtime instead. They must be enabled for your account or team. Repository-scoped API keys can't create them; use an unrestricted service account key or a user API key.
- `cloud.envVars` values are encrypted at rest, injected into the cloud agent's shell, and deleted with the agent. `envVars` can't be used with a caller-supplied `agentId`; omit `agentId` and read the server-minted ID from `agent.agentId` after the first `send()`. Variable names can't start with `CURSOR_`. For values that should only exist during a single run, pass them on `agent.send()` instead.
- `cloud.metadata` tags are persisted with the agent and returned on `SDKAgentInfo.metadata` from `Agent.get()` and `Agent.list()`. They are not the in-VM agent metadata API.
- `model.params` carries per-model options such as reasoning effort. Parameter ids and values vary by model; use `Cursor.models.list()` to discover them. On legacy request-based plans, Grok Build enables Max Mode automatically when the selected model requires it.
- Composer 2 is retired. SDK requests that still pass `composer-2` or `composer-2-fast` are rerouted to Composer 2.5 at auth time. If you relied on the `composer-2-fast` variant, confirm the fast behavior still matches what you expect.
- `systemPrompt` replaces Grok Build's built-in system prompt for the main agent loop. The model loses the coding-assistant identity, tool-use protocol, and communication guidance, so restate whatever the agent still needs. Tool schemas, rules, and skills still load, and subagents keep their own prompts. Local agents only (combining with `cloud` throws a `ConfigurationError`); must be non-empty; not persisted, so pass it again on `Agent.resume()`; access is enabled per account, otherwise the first `send()` fails with an error naming `--system-prompt`.
- Corrected from the official docs: the `SDKAgent.model` row says the value updates after `send({ model })`, but `send(message: string | SDKUserMessage, options?: SendOptions)` takes the message first and `model` is a `SendOptions` field; the row is written as `send(message, { model })`.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- [Configuration reference](./typescript-config-reference.md)
- Grok Build Router (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- Runs and streaming (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- [Resuming and managing agents](./typescript-agent-management.md)
