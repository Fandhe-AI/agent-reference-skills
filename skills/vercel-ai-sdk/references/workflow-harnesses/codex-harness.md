---
source: https://ai-sdk.dev/providers/ai-sdk-harnesses/codex
---

# Codex Harness

The Codex harness adapter connects `HarnessAgent` to the Codex app-server, which runs inside the session's sandbox (installed by the adapter's bootstrap recipe) and communicates with the host process over stdio.

## Signature / Usage

```bash
npm i @ai-sdk/harness @ai-sdk/harness-codex @ai-sdk/sandbox-vercel @workflow/world-local
```

```ts
import { codex, createCodex } from '@ai-sdk/harness-codex';
```

`codex` is equivalent to `createCodex()`.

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

const result = await agent.stream({
  session,
  prompt: 'Check the test failures and fix the production code.',
});

for await (const part of result.fullStream) {
  if (part.type === 'text-delta') {
    process.stdout.write(part.text);
  }
}
```

The environment needs `VERCEL_OIDC_TOKEN` for Vercel Sandbox and one of the Codex credentials below.

## Options / Props

```ts
const harness = createCodex({
  codexConfig: {
    model_reasoning_summary: 'concise',
  },
  webSearch: true,
});
```

| `createCodex()` setting | Description |
| --- | --- |
| `codexConfig` | Extra configuration passed to Codex as-is (`snake_case` keys). Adapter-managed values take precedence, except the overridable `model_reasoning_summary` default. |
| `webSearch` | `true` allows live web search (`web_search: 'live'`). Default `false`. |

### Structured output

Schema-backed: passed through the app-server's `turn/start` `outputSchema` parameter, which requires a JSON Schema compatible with OpenAI's strict mode.

### Authentication

`HarnessAgent`'s `auth` option configures it. By default credentials come from the host environment:

| Route | Variables |
| --- | --- |
| AI Gateway | `AI_GATEWAY_API_KEY` or `VERCEL_OIDC_TOKEN` (optional `AI_GATEWAY_BASE_URL`) |
| Direct OpenAI API | `OPENAI_API_KEY` or `CODEX_API_KEY` (optional `OPENAI_BASE_URL`) |

The API key stays on the host: Codex sends a placeholder that the sandbox proxy replaces via request transformations.

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { codex } from '@ai-sdk/harness-codex';
import { createWorld } from '@workflow/world-local'; // For local development.

const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: codex,
  world: createWorld(),
  auth: {
    mode: 'direct',
    env: {
      OPENAI_API_KEY: process.env.OPENAI_API_KEY,
    },
  },
  getSandboxSession,
});
```

### Sandbox

A network sandbox that supports request transformations is required, such as `@ai-sdk/sandbox-vercel`. No exposed ports are needed:

```ts
async function getSandboxSession({ sandboxId }: { sandboxId: string }) {
  try {
    return await resumeVercelNetworkSandboxSession({ sandboxId });
  } catch {
    return createVercelNetworkSandboxSession({
      sandboxId,
      runtime: 'node24',
      template: await agent.getSandboxTemplate(),
    });
  }
}
```

## Notes

- Stability: harness packages are experimental.
- This adapter implements Harness V2; see [Migrating from V1 to V2](./harness-migration-v1-to-v2.md). `reasoning` and `mcpServers` are set on `HarnessAgent`.
- Codex reads files through `shell`, so `builtinToolApprovalPolicy.overrides.fileReads` throws `HarnessCapabilityUnsupportedError`; configure `overrides.bashCommands` instead.
- Codex fixes its tool list when a thread starts, so `activeTools` / `inactiveTools` deny calls to disabled built-in tools rather than hiding them (`capabilities.builtinToolFiltering` is `false`).
- The app-server cannot disable loading repository-owned configuration such as `.codex/config.toml`; repository hooks still require separate per-hook trust.
- Source: https://ai-sdk.dev/providers/ai-sdk-harnesses/codex (ai@7.1.19, retrieved 2026-12-24)
- Distance: this is the AI SDK adapter around Codex, not the Codex CLI / config.toml / AGENTS.md reference (see openai-codex) nor the OpenAI API itself (see openai-api-core, openai-agents).

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness tools](./harness-tools.md)
- [Harness adapters](./harness-adapters.md)
