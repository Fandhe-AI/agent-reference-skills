---
source: https://ai-sdk.dev/providers/ai-sdk-harnesses/ai-sdk
---

# AI SDK Harness

The AI SDK harness adapter (`@ai-sdk/harness-ai-sdk`) turns any `ToolLoopAgent` configuration into a durable harness that works with `HarnessAgent`, instead of wrapping an external runtime such as Claude Code, Codex, or Pi.

## Signature / Usage

```bash
npm i @ai-sdk/harness @ai-sdk/harness-ai-sdk @ai-sdk/sandbox-vercel @workflow/world-local
```

```ts
import { aiSdk, createAiSdk } from '@ai-sdk/harness-ai-sdk';
import { createAiSdkBuiltinTools } from '@ai-sdk/harness-ai-sdk/builtin-tools';
```

`aiSdk` is a barebones default instance equivalent to `createAiSdk()`: no built-in instructions and no tools beyond `loadSkill`.

```ts
import {
  createHarnessSandboxTemplate,
  HarnessAgent,
} from '@ai-sdk/harness/agent';
import { createAiSdk } from '@ai-sdk/harness-ai-sdk';
import { createAiSdkBuiltinTools } from '@ai-sdk/harness-ai-sdk/builtin-tools';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { createWorld } from '@workflow/world-local'; // For local development.
import { tool } from 'ai';
import { z } from 'zod';

const weatherTool = tool({
  description: 'Get the current weather for a city.',
  inputSchema: z.object({ city: z.string() }),
  execute: async ({ city }) => ({ city, temperatureC: 21, condition: 'Sunny' }),
});

const harness = createAiSdk({
  // Configuration mostly matches `ToolLoopAgent`.
  tools: createAiSdkBuiltinTools(),
  instructions: 'You are a general agent with access to a sandbox.',
  defaultModel: 'openai/gpt-6-luna',
});

export const agent = new HarnessAgent({
  id: 'ai-sdk-weather-tool',
  harness,
  world: createWorld(),
  getSandboxSession: async ({ sandboxId }) => {
    try {
      return await resumeVercelNetworkSandboxSession({ sandboxId });
    } catch {
      return createVercelNetworkSandboxSession({
        sandboxId,
        runtime: 'node24',
        template: await createHarnessSandboxTemplate({ harnesses: [harness] }),
      });
    }
  },
  instructions: 'Your sole task is to help with weather-related user queries.',
  tools: { weather: weatherTool },
});
```

Here `createAiSdkBuiltinTools()` and the first instructions belong to the harness; `weather` and the second instructions are the application's, merged with the harness on every turn.

Wrap an existing `ToolLoopAgent` with `createAiSdk({ agent })`; its `instructions`, `tools`, `model`, `reasoning`, and other supported settings define the harness:

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { createAiSdk } from '@ai-sdk/harness-ai-sdk';
import { createWorld } from '@workflow/world-local'; // For local development.
import { ToolLoopAgent } from 'ai';
import { bashTool } from '@/lib/harness-tools';

const baseAgent = new ToolLoopAgent({
  model: 'openai/gpt-6-luna',
  instructions: 'You are a general agent with access to a sandbox.',
  tools: { bash: bashTool },
});

const harness = createAiSdk({ agent: baseAgent });

export const agent = new HarnessAgent({
  id: 'ai-sdk-custom-harness',
  harness,
  world: createWorld(),
  getSandboxSession,
});
```

## Options / Props

### createAiSdk vs HarnessAgent

| Setting | On `createAiSdk(...)` | On `new HarnessAgent(...)` |
| --- | --- | --- |
| `instructions` | Built-in system instructions of the harness | Appended after the built-in instructions (and skill / MCP prompt blocks) |
| `tools` | Built-in tools (gated by `builtinToolApprovalPolicy`, typed on `agent.tools`, filterable) | Host tools merged alongside them (gated by `toolApproval`; names must not collide) |
| model / reasoning | `defaultModel`, `defaultReasoning` | `model`, `reasoning` override them (changeable per turn with `prepareCall`) |
| Other | `compaction` | `skills`, `mcpServers`, `output`, `stopWhen`, `telemetry`, `auth`, `world`, `getSandboxSession` |

### Adapter settings

`createAiSdk(options)` accepts settings mirroring `ToolLoopAgentSettings`, or `{ agent }`.

| Name | Description |
| --- | --- |
| `tools` | Built-in tools; each is an AI SDK `FunctionTool` that may set `canonicalTool` and `replay`. |
| `canonicalTool` | Cross-harness metadata (`shell`, `readFile`, `writeFile`, `editFile`, etc.) so `builtinToolApprovalPolicy` category overrides apply. |
| `replay` | `'safe'` or `'never'` (default `'never'`): whether an interrupted call may be re-executed after a crash or drive handoff. |
| `instructions` | Built-in system instructions. |
| `defaultModel` | AI Gateway model slug used when `HarnessAgent` has no `model`. Defaults to `'anthropic/claude-sonnet-5.5'`. |
| `defaultReasoning` | Reasoning effort used when `HarnessAgent` has no `reasoning`. |
| `harnessId` | Defaults to `'ai-sdk'`, or `'ai-sdk-<agent.id>'` when wrapping a `ToolLoopAgent` with an `id`. |
| `compaction` | Automatic context compaction (below). |

| `compaction` key | Description |
| --- | --- |
| `maxContextTokens` | Context window size; compaction triggers when estimated usage exceeds `maxContextTokens - reserveTokens`. |
| `reserveTokens` | Headroom for the response and compaction overhead (default `16_384`). |
| `keepRecentTokens` | Token budget of recent messages kept verbatim (default `20_000`). |
| `model` | AI Gateway model slug for the summarization call (default: the turn's model). |
| `instructions` | Extra instructions appended to the summarization prompt. |

### Built-in tools

`createAiSdk()` exposes only the reserved `loadSkill` tool. `createAiSdkBuiltinTools()` adds:

| Tool | Description |
| --- | --- |
| `bash` | Runs Bash commands in the session's sandbox. |
| `readFile` | Reads text files from the sandbox. |
| `writeFile` | Creates or overwrites files in the sandbox. |
| `askUserQuestions` | Asks the user structured clarifying questions (client-executed). |
| `toolSearch` | Opt-in: `createAiSdkBuiltinTools({ toolSearch: true })` (or register `createAiSdkToolSearchTool()` under any name) enables `deferLoading: true` on host tools and `mcpServers`. Omitted on turns without deferred tools. |

## Notes

- Stability: harness packages are experimental.
- Skill support and compaction are the only capabilities the adapter handles itself; everything else relies on `ToolLoopAgent`.
- `HarnessAgent` owns telemetry, approval policies, structured output, and `prepareCall`; `telemetry` on a wrapped `ToolLoopAgent` is disabled internally to avoid duplicate spans.
- Authentication: model requests go through Vercel AI Gateway from the host (or browser) via `HarnessAgent`'s `auth`; by default `AI_GATEWAY_API_KEY` or `VERCEL_OIDC_TOKEN` (optional `AI_GATEWAY_BASE_URL`). Credentials never enter the sandbox.
- Sandbox: the harness runs in the host process (or browser) and needs no exposed ports. Provide `getSandboxSession` if built-in tools operate on a sandbox.
- Source: https://ai-sdk.dev/providers/ai-sdk-harnesses/ai-sdk (ai@7.1.19, retrieved 2026-12-24)

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness tools](./harness-tools.md)
- [Harness adapters](./harness-adapters.md)
- [ToolLoopAgent](../agents/tool-loop-agent.md)
