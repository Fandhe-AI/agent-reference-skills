---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/overview
---

# AI SDK Harnesses Overview

The AI SDK harness abstraction runs established agent harnesses (Claude Code, Codex, Pi, ...) through a single, durable AI SDK surface. A harness is a complete agent runtime owning workspace access, built-in coding tools, native session state, compaction, permission flows, and runtime-specific configuration.

## Signature / Usage

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { createWorld } from '@workflow/world-local';

async function getSandboxSession({ sandboxId }: { sandboxId: string }) {
  try {
    return await resumeVercelNetworkSandboxSession({ sandboxId });
  } catch {
    return createVercelNetworkSandboxSession({ sandboxId });
  }
}

export const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
});
```

## Options / Props

| Piece | Description |
| --- | --- |
| `HarnessAgent` | The AI SDK agent implementation used in application code. |
| Harness adapter | Package connecting to a runtime, e.g. `@ai-sdk/harness-claude-code`. |
| World | Storage and queue backend (e.g. `@workflow/world-vercel` or `@workflow/world-local`) that makes sessions durable across requests and background drives. |
| Sandbox provider | The isolated filesystem and process environment where the harness runs. |
| Session | The live conversation and workspace state for a harness run. |

| Result field | Notes |
| --- | --- |
| `result.text` | Text output. |
| `result.fullStream` / `result.textStream` | Streams. |
| `result.steps` | Steps. |
| `result.usage` / `result.totalUsage` | Usage. |
| `result.stoppedBy` | Why the response ended. |

### Durable and non-durable mode

With a `world`, the session log, tool effects, approvals, and stream history are persisted there, so any process can reconnect with `sessionId`, `sandboxId`, and `runId`. Without a `world`, state stays in memory for the lifetime of the process and the application exports and persists it itself:

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';

async function getSandboxSession({ sandboxId }: { sandboxId: string }) {
  try {
    return await resumeVercelNetworkSandboxSession({ sandboxId });
  } catch {
    return createVercelNetworkSandboxSession({ sandboxId });
  }
}

export const agent = new HarnessAgent({
  harness: claudeCode,
  getSandboxSession,
});
```

## Notes

- Stability: harness packages are **experimental**; expect breaking changes between releases.
- The harness abstraction is separate from the provider/model abstraction: providers expose models to `generateText` / `streamText`; harnesses expose agent runtimes to `HarnessAgent`.
- `HarnessAgent.generate()` returns an AI SDK `GenerateTextResult` and `stream()` returns a `StreamTextResult`, so a harness stream can be passed to `toUIMessageStream` and rendered with `useChat`.
- Use a harness when an existing runtime should drive the task (sandboxed coding agents, built-in tools and permission model, durable multi-turn sessions). Use providers and models for direct control over the model call, tool loop, settings, or a custom agent architecture.
- Session logs and rotated credentials are stored in the `world`; if the implementation does not encrypt storage by default, configure encryption. In non-durable mode set `WORKFLOW_ENCRYPTION_SECRET` (32-byte base64, shared by all processes that export and resume) when persisting checkpoints.
- Execution environments differ by adapter; review the adapter's runtime location and security guidance before use.
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/overview (ai@7.1.19, retrieved 2026-12-24)
- Distance: this page covers the AI SDK abstraction that drives Claude Code / Codex-like runtimes, not their own CLIs or configuration. For Claude Code itself see the anthropic-claude-code* skills and anthropic-agent-sdk; for Codex itself see openai-codex.

## Related

- [HarnessAgent](./harness-agent.md)
- [Migrating from V1 to V2](./harness-migration-v1-to-v2.md)
- [Harness skills](./harness-skills.md)
- [Harness adapters](./harness-adapters.md)
- [Harness UI](./harness-ui.md)
- [Harness terminal UI](./harness-terminal-ui.md)
