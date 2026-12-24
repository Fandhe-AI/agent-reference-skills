---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/harness-adapters
---

# Harness Adapters

Harness adapters connect `HarnessAgent` to a specific agent runtime. They are the harness equivalent of AI SDK model providers: each wraps one runtime and normalizes sessions, stream events, tools, usage, lifecycle state, and configuration into the harness contract.

## Signature / Usage

An adapter instance is passed as `harness`:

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

### HarnessV2 adapters

Native durability, steering, granular session controls, and unified approval policies.

| Adapter | Package |
| --- | --- |
| AI SDK | `@ai-sdk/harness-ai-sdk` |
| Claude Code | `@ai-sdk/harness-claude-code` |
| Codex | `@ai-sdk/harness-codex` |
| fx | `@ai-sdk/harness-fx` |
| OpenCode | `@ai-sdk/harness-opencode` |
| Pi | `@ai-sdk/harness-pi` |

### HarnessV1 adapters

Still on the legacy specification; the official page says they will be migrated to V2 soon.

| Adapter | Package |
| --- | --- |
| Cline | `@ai-sdk/harness-cline` |
| Cursor | `@ai-sdk/harness-cursor` |
| Deep Agents | `@ai-sdk/harness-deepagents` |
| GitHub Copilot | `@ai-sdk/harness-github-copilot` |
| Grok Build | `@ai-sdk/harness-grok-build` |

Coming soon: Amp (`@ai-sdk/harness-amp`), Goose (`@ai-sdk/harness-goose`), Mastra (`@ai-sdk/harness-mastra`).

### Capabilities

| Adapter | Runtime location | Durable execution | Steering | Structured output | Image input |
| --- | --- | --- | --- | --- | --- |
| AI SDK | Host process, or browser | Yes | Yes | Yes | Yes |
| Claude Code | Sandbox CLI | Yes | Yes | Yes | Yes |
| Codex | Sandbox CLI | Yes | Yes | Yes | Yes |
| fx | Host process, or browser | Yes | Yes | Yes | Yes |
| OpenCode | Host process | Yes | Yes | No | Yes |
| Pi | Host process | Yes | Yes | No | Yes |
| Cline | Host process | No | No | Yes | Yes |
| Cursor | Sandbox via ACP | No | No | No | Yes |
| Deep Agents | Sandbox bridge | No | No | Yes | Yes |
| GitHub Copilot | Sandbox via ACP | No | No | No | Yes |
| Grok Build | Sandbox via ACP | No | No | No | Yes |

## Notes

- Stability: harness packages are experimental.
- The capability table renders the check / cross marks of the official page as Yes / No.
- Dedicated pages in this skill: [AI SDK](./ai-sdk-harness.md), [Claude Code](./claude-code-harness.md), [Codex](./codex-harness.md). The other adapter pages on ai-sdk.dev are not captured here.
- The `HarnessV1` adapters are used with the V1 API; see [Migrating from V1 to V2](./harness-migration-v1-to-v2.md).
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/harness-adapters (ai@7.1.19, retrieved 2026-12-24)
- Distance: adapters drive Claude Code / Codex / similar runtimes through the AI SDK; for those products' own docs see anthropic-claude-code*, anthropic-agent-sdk and openai-codex.
- Distance: the Grok Build harness adapter (`@ai-sdk/harness-grok-build`) is the AI SDK side; Grok Build itself (the `grok` CLI, configuration, ACP) is covered by the xai-grok-build skill.

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness providers](./harness-providers.md)
- [AI SDK harness](./ai-sdk-harness.md)
- [Claude Code harness](./claude-code-harness.md)
- [Codex harness](./codex-harness.md)
