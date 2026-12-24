---
source: https://ai-sdk.dev/providers/ai-sdk-harnesses/claude-code
---

# Claude Code Harness

The Claude Code harness adapter connects `HarnessAgent` to Claude Code through `@anthropic-ai/claude-agent-sdk`. The Agent SDK runs in the host process and launches the `claude` CLI inside the session's sandbox, which the adapter's bootstrap recipe installs automatically.

## Signature / Usage

```bash
npm i @ai-sdk/harness @ai-sdk/harness-claude-code @ai-sdk/sandbox-vercel @workflow/world-local
```

```ts
import { claudeCode, createClaudeCode } from '@ai-sdk/harness-claude-code';
```

`claudeCode` is equivalent to `createClaudeCode()`.

```ts
import {
  createHarnessSandboxTemplate,
  HarnessAgent,
} from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { createWorld } from '@workflow/world-local'; // For local development.

const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  model: 'claude-sonnet-5-5',
  world: createWorld(),
  getSandboxSession: async ({ sandboxId }) => {
    try {
      return await resumeVercelNetworkSandboxSession({ sandboxId });
    } catch {
      return createVercelNetworkSandboxSession({
        sandboxId,
        runtime: 'node24',
        template: await createHarnessSandboxTemplate({
          harnesses: [claudeCode],
        }),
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

The environment needs `VERCEL_OIDC_TOKEN` for Vercel Sandbox and one of the Claude Code credentials below.

## Options / Props

```ts
const harness = createClaudeCode({
  autoMode: {
    enabled: true,
    additionalDirectories: ['/shared'],
  },
  maxBudgetUsd: 5,
  env: {
    DEPLOYMENT_ENV: 'staging',
  },
});
```

| `createClaudeCode()` setting | Description |
| --- | --- |
| `autoMode` | Claude Code's classifier-based `auto` permission mode; boolean or `{ enabled, additionalDirectories }`. Default `false`. |
| `skillOverrides` | Per-skill visibility: `on`, `name-only`, `user-invocable-only`, or `off`. |
| `maxBudgetUsd` | Maximum estimated spend in USD per Claude query; exceeding it stops the query with an error. |
| `fallbackModel` | Fallback model ID, or a comma-separated list tried in order, when the primary `model` is overloaded or unavailable. |
| `excludeDynamicSections` | Moves per-session sections (working directory, memory, git status) from the system prompt to the first user message, so the prompt can be cached. |
| `agentProgressSummaries` | Periodic summaries of running subagents on `raw` `task_progress` stream parts. |
| `forwardSubagentText` | Forwards subagent text and reasoning as `raw` stream parts. |
| `backgroundTasks` | Enables background tasks. Default `false` (sets `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`, since they do not survive drive boundaries durably). When `true`, the drive stays open while non-ambient background tasks run. |
| `env` | Extra environment variables for the Claude Code process; adapter-managed authentication and proxy variables take precedence. |
| `managedSettings` | Restrictive policy-tier settings (e.g. `permissions.deny`, `deniedMcpServers`, `availableModels`, sandbox network restrictions). Permissive keys are ignored; `settingSources` and user-tier `settings` are intentionally unsupported. |
| `agents` | Subagent definitions keyed by name: `description`, `prompt`, optional `tools`, `disallowedTools`, `model`, `skills`, `maxTurns`, `effort`. Tool names are native (`Read`, `Bash`, `mcp__harness__<toolName>`); `model` is `inherit` / `sonnet` / `opus` / `haiku` or a model ID. |

### Structured output

Schema-backed: the JSON Schema is passed through the Agent SDK's `outputFormat` option and `structured_output` is returned as JSON text.

### Harness Options

| `providerOptions.claudeCode` value | Where | Effect |
| --- | --- | --- |
| `isSynthetic` | user messages (`messages`, `prompt`, `steer`) | Marks a message as not written by the human user. |
| `clientComposed` | user messages | Delivers the text verbatim, without `@path` expansion or `/` slash-command dispatch. |
| `endTurn` | host tools | Ends the turn right after a successful call, without another model step. |

### Auto Permission Mode

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { createClaudeCode } from '@ai-sdk/harness-claude-code';

const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: createClaudeCode({
    autoMode: {
      enabled: true,
      additionalDirectories: ['/shared'],
    },
  }),
  world,
  getSandboxSession,
});
```

With `autoMode`, the adapter passes `permissionMode: 'auto'` (and `additionalDirectories`) to Claude Code, whose classifier evaluates built-in calls that pass `builtinToolApprovalPolicy`. Host tools (`mcp__harness__*`) bypass the classifier and remain governed by `toolApproval`. Calls the classifier escalates to `canUseTool` cannot suspend durably and are denied. Availability depends on provider and model eligibility; observe the effective mode on `raw` parts:

```ts
for await (const part of result.fullStream) {
  if (part.type === 'raw') {
    const raw = part.rawValue as {
      type?: string;
      subtype?: string;
      permissionMode?: string;
    };
    if (
      raw.type === 'system' &&
      (raw.subtype === 'init' || raw.subtype === 'status')
    ) {
      console.log('Effective Claude Code permission mode:', raw.permissionMode);
    }
  }
}
```

### Authentication

`HarnessAgent`'s `auth` option configures it. By default the adapter resolves credentials from the host environment:

| Route | Variables |
| --- | --- |
| AI Gateway | `AI_GATEWAY_API_KEY` or `VERCEL_OIDC_TOKEN` (optional `AI_GATEWAY_BASE_URL`) |
| Direct Anthropic API | `ANTHROPIC_API_KEY` or `ANTHROPIC_AUTH_TOKEN` (optional `ANTHROPIC_BASE_URL`) |
| Claude OAuth login | `CLAUDE_CODE_OAUTH_JSON` or a local Claude Code login credential on the host |

The API key stays on the host: the sandbox proxy injects it into outbound requests via request transformations, so it never enters the sandbox.

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import { createWorld } from '@workflow/world-local'; // For local development.

const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  world: createWorld(),
  auth: {
    mode: 'direct',
    env: {
      ANTHROPIC_API_KEY: process.env.ANTHROPIC_API_KEY,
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
- Known limitation: since the adapter disables project-level configuration and hooks for security reasons, Claude Code does not discover project-level skills and `AGENTS.md` instructions natively.
- Source: https://ai-sdk.dev/providers/ai-sdk-harnesses/claude-code (ai@7.1.19, retrieved 2026-12-24)
- Distance: this page is the AI SDK adapter that drives Claude Code, not Claude Code's own settings, CLI, or hooks (see anthropic-claude-code, anthropic-claude-code-extend, anthropic-claude-code-admin) and not the Claude Agent SDK itself (see anthropic-agent-sdk).

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness tools](./harness-tools.md)
- [Harness adapters](./harness-adapters.md)
