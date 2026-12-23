---
source: https://ai-sdk.dev/providers/ai-sdk-harnesses
---

# AI SDK Harnesses (providers index)

AI SDK harness adapters connect `HarnessAgent` to established agent runtimes. They are separate from model providers, but expose AI SDK-compatible stream and response primitives.

## Signature / Usage

```ts
import {
  createHarnessSandboxTemplate,
  HarnessAgent,
} from '@ai-sdk/harness/agent';
import { codex } from '@ai-sdk/harness-codex';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { createWorld } from '@workflow/world-local'; // For local development.

const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: codex,
  model: 'gpt-6-luna',
  world: createWorld(),
  getSandboxSession: async ({ sandboxId }) => {
    try {
      return await resumeVercelNetworkSandboxSession({ sandboxId });
    } catch {
      return createVercelNetworkSandboxSession({
        sandboxId,
        runtime: 'node24',
        template: await createHarnessSandboxTemplate({ harnesses: [codex] }),
      });
    }
  },
});

const session = await agent.createSession({ sandboxId: 'my-sandbox' });
const result = await agent.generate({
  session,
  prompt: 'Inspect this project.',
});
console.log(result.text);
```

## Options / Props

Adapter pages listed on the official index: AI SDK (build your own durable harness from a `ToolLoopAgent`), Claude Code, Cline, Codex, Cursor, Deep Agents, fx, GitHub Copilot, Grok Build, OpenCode, Pi, and Agent Client Protocol.

## Notes

- All harness adapters are used with `HarnessAgent`.
- Stability: harness packages are experimental.
- Only the AI SDK, Claude Code, and Codex adapter pages are captured in this skill; see [Harness adapters](./harness-adapters.md) for the V1 / V2 split and capabilities.
- Source: https://ai-sdk.dev/providers/ai-sdk-harnesses (ai@7.1.19, retrieved 2026-12-24)
- Distance: see anthropic-claude-code*, anthropic-agent-sdk and openai-codex for the products themselves.

## Related

- [Harness adapters](./harness-adapters.md)
- [AI SDK harness](./ai-sdk-harness.md)
- [Claude Code harness](./claude-code-harness.md)
- [Codex harness](./codex-harness.md)
- [HarnessAgent](./harness-agent.md)
