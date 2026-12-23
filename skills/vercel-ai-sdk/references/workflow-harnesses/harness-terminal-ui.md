---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/terminal-ui
---

# Harnesses with Terminal UI

`@ai-sdk/tui` can render harness streams, tool calls, reasoning sections, and approval prompts in a terminal. Because `HarnessAgent` requires a session for `generate` and `stream`, wrap it with a small `AgentTUIAgent` adapter that injects one session for the lifetime of the terminal UI.

## Signature / Usage

```bash
npm i @ai-sdk/tui @ai-sdk/harness @ai-sdk/harness-codex @ai-sdk/sandbox-vercel @workflow/world-local
```

`tui.ts`:

```ts
import { HarnessAgent, type HarnessAgentSession } from '@ai-sdk/harness/agent';
import { codex } from '@ai-sdk/harness-codex';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { runAgentTUI, type AgentTUIAgent } from '@ai-sdk/tui';
import { createWorld } from '@workflow/world-local';

const agent = new HarnessAgent({
  id: 'codex-tui',
  harness: codex,
  world: createWorld(),
  getSandboxSession: async ({ sandboxId }) => {
    try {
      return await resumeVercelNetworkSandboxSession({ sandboxId });
    } catch {
      return createVercelNetworkSandboxSession({ sandboxId });
    }
  },
});

function createTUIAgent({
  agent,
  session,
}: {
  agent: HarnessAgent<any, any, any>;
  session: HarnessAgentSession;
}): AgentTUIAgent {
  return {
    version: 'agent-v1',
    id: agent.id,
    tools: agent.tools,
    generate(request) {
      return agent.generate({
        ...request,
        session,
      } as Parameters<typeof agent.generate>[0]);
    },
    stream(request) {
      return agent.stream({
        ...request,
        session,
      } as Parameters<typeof agent.stream>[0]);
    },
  } as AgentTUIAgent;
}

const session = await agent.createSession({
  sandboxId: 'codex-tui',
});

await runAgentTUI({
  title: 'Codex',
  agent: createTUIAgent({ agent, session }),
  tools: 'auto-collapsed',
  reasoning: 'collapsed',
});
```

## Notes

- Stability: harness packages are experimental.
- The terminal UI runs until the user exits with `Esc` or `Ctrl+C`.
- The session is backed by a durable `world`: save `{ sessionId: session.sessionId, sandboxId: session.sandboxId, runId: session.runId }` and pass those IDs to `agent.createSession(...)` to resume the conversation in a later run.
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/terminal-ui (ai@7.1.19, retrieved 2026-12-24)

## Related

- [Terminal UI](./terminal-ui.md)
- [runAgentTUI](./run-agent-tui.md)
- [HarnessAgent](./harness-agent.md)
