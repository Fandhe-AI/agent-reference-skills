---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Errors and Known Limitations

All SDK errors extend `CursorSdkError` (re-exported as `CursorAgentError`). Use `isRetryable` to drive retry logic, and `code` / `status` / `requestId` for diagnostics.

## Signature / Usage

```typescript
class CursorSdkError extends Error {
  readonly isRetryable: boolean;
  readonly code?: string;       // stable SDK / backend code
  readonly status?: number;     // HTTP status if available
  readonly cause?: unknown;     // wrapped underlying error
  readonly endpoint?: string;
  readonly requestId?: string;
  readonly operation?: string;  // SDK operation that produced the error
}
```

### IntegrationNotConnectedError

```typescript
class IntegrationNotConnectedError extends ConfigurationError {
  readonly provider: string;   // e.g. "github", "gitlab", "azure-devops"
  readonly helpUrl: string;    // dashboard link to reconnect
}
```

Adapted (not in the official docs): the first `send()` is inside the `try` (the cloud agent is created on the first send, where an unconnected SCM provider is reported), and errors other than `IntegrationNotConnectedError` are rethrown instead of being caught silently.

```typescript
import { Agent, IntegrationNotConnectedError } from "@cursor/sdk";

try {
  const agent = await Agent.create({
    apiKey: process.env.CURSOR_API_KEY!,
    cloud: {
      repos: [{ url: "https://github.com/your-org/private-repo" }],
    },
  });
  await agent.send("Add a README with setup instructions");
} catch (err) {
  if (err instanceof IntegrationNotConnectedError) {
    console.error(err.provider, err.helpUrl);
  }
  throw err;
}
```

### AgentBusyError

```typescript
class AgentBusyError extends CursorAgentError {}
```

```typescript
import { Agent, AgentBusyError } from "@cursor/sdk";

const agent = await Agent.resume("bc-00000000-0000-0000-0000-000000000001");

try {
  await agent.send({ text: "Also add tests for the auth middleware." });
} catch (err) {
  if (err instanceof AgentBusyError) {
    const runs = await Agent.listRuns(agent.agentId, { runtime: "cloud", limit: 1 });
    const active = runs.items[0];
    if (active?.status === "running") {
      await active.cancel();
    }
    await agent.send({ text: "Also add tests for the auth middleware." });
    return;
  }
  throw err;
}
```

### UnsupportedRunOperationError

```typescript
class UnsupportedRunOperationError extends ConfigurationError {
  readonly operation: RunOperation;
}
```

## Options / Props

| Error class | Typical message | Likely cause | Recommended fix |
| :--- | :--- | :--- | :--- |
| `AuthenticationError` | "Invalid API key" | Missing or wrong `CURSOR_API_KEY`, expired token, or admin disabled the key. | Generate a new key from [API Keys](https://grok.com/dashboard/api-keys) (user) or [Team settings](https://grok.com/dashboard/workspace-settings) (service account). Confirm the key has permission for the operation. |
| `RateLimitError` | "Rate limit exceeded" or "Usage limit exceeded" | Burst limit or monthly usage cap. | Back off using exponential delay (the SDK reports `isRetryable: true` for transient cases). For monthly cap, raise the plan's [usage limit](https://docs.grok.com/build/agents-window/help/models-and-usage/usage-limits). |
| `ConfigurationError` | "Bad model name", "API key not supported", "File unsupported" | Invalid `model.id`, missing required `params`, unsupported file in a tool call, or an admin policy blocking the request. | Call `Cursor.models.list()` to confirm the id and params. Check repo / file paths exist. |
| `AgentBusyError` | "Agent is busy" | Sending a follow-up while the same cloud agent already has a run in `CREATING` or `RUNNING` state. | Wait for the active run to finish, cancel it, or poll `Agent.listRuns()` before sending again. |
| `IntegrationNotConnectedError` | "\[provider] integration is not connected" | Creating a cloud agent for a repo whose SCM provider isn't connected to your Grok Build team. | Open `error.helpUrl` to reconnect the provider, then retry. |
| `NetworkError` | "Service unavailable", "Timeout" | Transient backend issue, network partition, or deadline exceeded. | Retry with backoff. Inspect `error.requestId` if you need to file a support ticket. |
| `UnsupportedRunOperationError` | "Operation "stream" is not supported on this runtime" | Calling a `Run` method the current runtime can't satisfy (e.g. streaming on a re-fetched local run that already finished). | Guard with `run.supports(operation)` / `run.unsupportedReason(operation)` first. |
| `AgentNotFoundError` | "Agent not found" | The requested agent does not exist or is not visible under the resolved local workspace. | Check the agent ID, `cwd`, and `local.store`. |
| `UnknownAgentError` | Server-defined message | Unclassified backend or runtime error. | Inspect `error.code` and `error.cause` for the underlying detail. |

## Notes

- Some errors carry a one-click resolution link (`error.helpUrl`), most commonly `IntegrationNotConnectedError`. The default error message doesn't include `helpUrl`, so log it explicitly.
- `isRetryable` is `false` for `agent_busy`: retrying immediately keeps failing until the active run reaches a terminal status or you cancel it. Other `409` responses, such as `agent_archived`, throw `ConfigurationError`. Local agents do not return `agent_busy`; use `send(message, { local: { force: true } })` to expire a stuck local run.
- Adapted from the official docs: the `IntegrationNotConnectedError` example catches every error and only logs the integration case, so authentication, configuration, and network errors end silently; the example rethrows after logging, as the `AgentBusyError` example on the same page does for other errors. The source calls only `Agent.create()`, which validates options and returns a handle immediately (see [Creating agents](./typescript-create-agent.md)); the cloud agent is created by the first `send()` (the changelog's "the first send that creates the agent"), so the example sends a prompt inside the same `try`.
- Corrected from the official docs: the source writes `send({ local: { force: true } })`, but `SDKAgent.send(message: string | SDKUserMessage, options?: SendOptions)` takes the message first, and `local.force` is a `SendOptions` field (see [Creating agents](./typescript-create-agent.md)); the call is written as `send(message, { local: { force: true } })`.
- Known limitations:
  - Inline `mcpServers` are not persisted across `Agent.resume()`.
  - Custom tools (`local.customTools`), Auto-review (`local.autoReview`), custom stores (`local.store`), toolset restrictions (`tools`, `disallowedTools`), and `systemPrompt` are local agents only. Cloud agents reject `local.customTools` on `send()` and persist server-side.
  - `tools`, `disallowedTools`, and `systemPrompt` are not persisted on the agent; pass them again on `Agent.resume()`.
  - Artifact download is not implemented for local agents.
  - `local.settingSources` (and the file-based MCP / subagent paths it gates) does not apply to cloud agents.
  - Hooks are file-based only (`.cursor/hooks.json`). No programmatic callbacks.
  - The SDK doesn't auto-discover credentials from a local Grok Build app installation. Set `CURSOR_API_KEY` (or pass `apiKey`) explicitly, or mint a key with `Cursor.auth.login()`.
  - Local mode requires Node.js 22.13 or later and platform sandbox-helper support. The default store needs `node:sqlite`; when it's unavailable, `Agent.create()` throws a `ConfigurationError` until you configure `JsonlLocalAgentStore` or another store.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- Runs and sending messages (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- [Resuming and managing agents](./typescript-agent-management.md)
- [Cursor namespace](./typescript-cursor-namespace.md)
