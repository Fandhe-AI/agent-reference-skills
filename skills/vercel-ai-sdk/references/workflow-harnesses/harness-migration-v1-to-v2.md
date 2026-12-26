---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/migrating-from-v1-to-v2
---

# Migrating HarnessAgent from V1 to V2

`HarnessAgent` V2 replaces the V1 session model with native durable execution backed by a World (`@workflow/world-vercel` or `@workflow/world-local`), and in-sandbox harness adapters no longer use a bridge layer for host-sandbox communication. The `HarnessV2` adapter specification replaces `HarnessV1`; the consumer-facing API is largely backward compatible.

## Signature / Usage

Upgrade `@ai-sdk/harness` and the harness adapter package(s) together. A `HarnessV2` adapter with an older `@ai-sdk/harness` 1.x installation is not supported.

```bash
pnpm add @ai-sdk/harness@latest @ai-sdk/harness-claude-code@latest
```

Sandbox resolution moves from `createSession({ sandboxSession })` to the constructor:

```ts
// Before (V1)
const sandboxSession = await createVercelNetworkSandboxSession({
  runtime: 'node24',
  ports: [4000],
  template: await agent.getSandboxTemplate(),
});
const session = await agent.createSession({ sandboxSession });

// After (V2)
const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession: async ({ sandboxId, abortSignal, getSandboxTemplate }) => {
    try {
      return await resumeVercelNetworkSandboxSession({
        sandboxId,
        abortSignal,
      });
    } catch {
      return createVercelNetworkSandboxSession({
        sandboxId,
        abortSignal,
        runtime: 'node24',
        template: await getSandboxTemplate(),
      });
    }
  },
});
const session = await agent.createSession({ sandboxId: 'my-sandbox' });
```

Built-in tool approvals move from `permissionMode` to `builtinToolApprovalPolicy`:

```ts
// Before (V1)
new HarnessAgent({
  harness: pi,
  permissionMode: 'allow-edits',
});

// After (V2)
new HarnessAgent({
  id: 'coding-assistant',
  harness: pi,
  world: createWorld(),
  getSandboxSession,
  builtinToolApprovalPolicy: {
    status: 'user-approval',
    overrides: {
      fileReads: {
        status: 'user-approval',
        rules: [{ path: '$WORKDIR/**', status: 'approved' }],
      },
      fileEdits: {
        status: 'user-approval',
        rules: [
          { path: '$WORKDIR/**', status: 'approved' },
          { path: '/**/AGENTS.md', status: 'user-approval' },
          { path: '/**/.agents/**', status: 'user-approval' },
        ],
      },
    },
  },
});
```

## Options / Props

### What changes

| V1 | V2 |
| --- | --- |
| `@ai-sdk/workflow-harness`, or `session.detach()` / `session.stop()` / `session.suspendTurn()` persisting `resumeFrom` / `continueFrom` blobs | Pass `world` and a stable `id` to `new HarnessAgent(...)`; state is persisted in the `world` |
| Resume with the opaque blob | `agent.createSession({ sessionId, sandboxId, runId })` |
| `session.detach()` in a setup without durability | `agent.exportCheckpoint({ session, evict: true })`, then `agent.createSession({ sandboxId, resumeFrom })` (non-durable mode, no `world`) |
| `sandboxSession` passed into `createSession()` | `getSandboxSession` is **required** on the constructor, even if an existing `sandboxSession` is also passed to `createSession()` |
| `ports: [4000]` for the bridge | No bridge ports are required |
| `permissionMode` | `builtinToolApprovalPolicy` (`permissionMode` is deprecated: it logs a warning and maps to a default policy unless `builtinToolApprovalPolicy` is set) |
| `needsApproval` on host tool definitions | `toolApproval` on `HarnessAgent` |
| Renamed cross-harness built-in tool names | Real native tool names; common mappings are in `toolMetadata.canonicalTool` |
| `session.suspendTurn()` + `continueFrom` + `agent.continueStream()` / `agent.continueGenerate()` | Check `result.stoppedBy` and continue as below |
| `debug`, `onLog` | Deprecated (emit warnings); use `telemetry` or `registerTelemetry(...)` (for example `@ai-sdk/otel`, `@vercel/agent-runs/ai-sdk`) |

- `@ai-sdk/workflow-harness` is deprecated and does **not** work with `HarnessV2` adapters (it throws if given a `HarnessV2` agent).
- Existing V1 sessions (`resumeFrom` / `continueFrom` state persisted from V1) are not compatible with V2 and cannot be resumed with a `HarnessV2` adapter. Finish or discard stored V1 sessions and start new sessions after upgrading.
- In Next.js, wrap `next.config.ts` with `withDurableHarnessAgent` from `@ai-sdk/harness/next` to expose the background queue handler route.
- An instantiated `sandboxSession` passed to `createSession()` is only used within that process; for durable background drives only its `sandboxId` is stored. `agent.getSandboxTemplate()` remains available for pre-bootstrapped snapshots; inside `getSandboxSession` use the `getSandboxTemplate()` argument (`@ai-sdk/harness` 2.0.14).

### Adapter options moved to HarnessAgent

| Adapter | V1 creator option | V2 `HarnessAgent` option |
| --- | --- | --- |
| All adapters | `auth` | `auth` (`'auto'`, `'ai-gateway'`, `'direct'`, `'login'`, or `{ mode, env, provider, readHostUserCredentials }`) |
| All adapters | `mcpServers` | `mcpServers` (remote Streamable HTTP servers) |
| Claude Code | `thinking` / `effort` | `reasoning` |
| Codex | `reasoningEffort` | `reasoning` |
| fx | `effort`, `headers` | `reasoning`, `headers` |
| OpenCode | `reasoningVariant`, `provider` | `reasoning`, `auth: { provider }` |
| Pi | `thinkingLevel` | `reasoning` |

A raw environment record such as `auth: { ANTHROPIC_API_KEY: key }` must be wrapped: `auth: { env: { ANTHROPIC_API_KEY: key } }`.

### Constructor-only settings

Background drives reconstruct `HarnessAgent` from its constructor in any process, so unserializable options are only accepted on `new HarnessAgent(...)` and are rejected on `generate()`, `stream()`, `prompt()`, and `createSession()`.

- Move per-call lifecycle callbacks (`onStart`, `onStepStart`, ..., `onEnd`), `telemetry`, and `stopWhen` to the constructor.
- Do not pass `toolsContext` or `runtimeContext` to `createSession()`; derive per-turn values from serializable `call.options` in `prepareCall`.
- Do not override `tools` in `prepareCall`; declare all host tools on the constructor and toggle them per turn with `activeTools` or `inactiveTools`.

### Continuing client tools and stopWhen slices

| Case | How to continue |
| --- | --- |
| `result.stoppedBy` | `'tool-without-execute'`, `'approval'`, `'stop-condition'`, or `'model'` |
| Client tools with `generate()` / `stream()` | Pass a trailing `tool` message with `tool-result` parts (or `useChat`'s `addToolOutput()` + `sendMessage()`) |
| `stopWhen` or paused turns | `generate({ session, messages: [] })` / `stream({ session, messages: [] })` (or `useChat`'s `sendMessage()`) |
| Granular APIs | `agent.sendToolResults({ session, results })`, `agent.sendToolApprovalResponses({ session, responses })`, `agent.continue({ session })`, then `agent.drive({ session })` |

## Notes

- Stability: harness packages are experimental.
- V2 adapters: AI SDK, Claude Code, Codex, fx, OpenCode, Pi. Still on `HarnessV1` (the official page says they will be migrated soon): Cline, Cursor, Deep Agents, GitHub Copilot, Grok Build, and the ACP adapter. With those adapters keep using the V1 API.
- `HarnessAgent` in `@ai-sdk/harness` 2.0.14 accepts both kinds of adapter; with a V1 adapter `createSession({ sandboxSession })` is required. `HarnessAgentSession` for V2 carries only the handle (`sessionId`, `sandboxId`, `runId`, ...); `destroy()`, `detach()`, `stop()`, `suspendTurn()` and `readHistory()` exist only on the V1 side (package source).
- `resumeFrom` on a V2 agent is for non-durable mode only; passing it in durable mode throws (`@ai-sdk/harness` 2.0.14 source).
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/migrating-from-v1-to-v2 (ai@7.1.20, retrieved 2026-12-26)

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness tools](./harness-tools.md)
- [Harness adapters](./harness-adapters.md)
- [Workflow utilities](./workflow-utilities.md)
