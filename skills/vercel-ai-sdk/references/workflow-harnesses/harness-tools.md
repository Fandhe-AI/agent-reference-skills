---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/tools
---

# Harness Tools

Harnesses have three tool surfaces: built-in tools of the runtime (file reads, edits, shell, web search), AI SDK tools passed to `HarnessAgent` with `tools` (host-executed or client-side), and remote MCP servers configured with the top-level `mcpServers` setting.

## Signature / Usage

Each adapter declares its built-in tools; `HarnessAgent` merges them with host tools into `agent.tools`, under the runtime's native names:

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

agent.tools.Bash;
agent.tools.Read;
agent.tools.Edit;
```

Host-executed tools are passed as with `ToolLoopAgent`; `HarnessAgent` runs them in the host process, records the result durably, and returns it to the runtime:

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import { createWorld } from '@workflow/world-local';
import { tool } from 'ai';
import { z } from 'zod';

const weather = tool({
  description: 'Get the current temperature for a city.',
  inputSchema: z.object({
    city: z.string(),
  }),
  execute: async ({ city }) => {
    const temperatures: Record<string, number> = {
      Paris: 12,
      Tokyo: 18,
      Reykjavik: 3,
    };

    return { city, celsius: temperatures[city] ?? 20 };
  },
});

export const agent = new HarnessAgent({
  id: 'weather-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  tools: { weather },
});
```

## Options / Props

| Setting | Description |
| --- | --- |
| `tools` | Host-executed and client-side AI SDK tools. Omit `execute` for client-side tools. Names must not collide with built-in tool names. |
| `toolsContext` | Turn-scoped context for tools declaring `contextSchema`. |
| `mcpServers` | Remote Streamable HTTP MCP servers. |
| `activeTools` / `inactiveTools` | Allowlist / denylist over built-in and host tool names. Pass only one. |
| `builtinToolApprovalPolicy` | Approval policy for built-in tools. |
| `toolApproval` | Approval status per host-executed tool. |

### Built-in tool metadata

Built-in calls are executed by the runtime, only on the sandbox provided, never on the host filesystem. Stream parts carry `providerExecuted: true` and `toolMetadata.canonicalTool` (for example `{ kind: 'readFile', filePath }` or `{ kind: 'shell', command }`).

### Tool context

```ts
const lookupAccount = tool({
  inputSchema: z.object({}),
  contextSchema: z.object({ userId: z.string() }),
  execute: async (_, { context }) => {
    return loadAccount(context.userId);
  },
});

const agent = new HarnessAgent({
  id: 'account-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  tools: { lookupAccount },
  toolsContext: {
    lookupAccount: { userId: 'user-123' },
  },
});
```

Use `prepareCall` to derive per-turn `toolsContext` from serializable call `options`; because `toolsContext` is host-only, `prepareCall` re-runs when a durable turn resumes in a later drive. Missing or invalid context fails before the tool executes; the error returned to the runtime is intentionally generic, and the detailed validation error is only passed to host callbacks such as `onToolExecutionEnd`.

### Client-side tools

```ts
const getUserName = tool({
  description: 'Ask the user to enter their name in the client.',
  inputSchema: z.object({}),
});
```

The response ends with `result.stoppedBy === 'tool-without-execute'` while the turn waits in the session log. Send a trailing `tool` message with the `tool-result` part to continue:

```ts
const first = await agent.generate({
  session,
  prompt: 'Ask for the user name with getUserName, then greet them.',
});

if (first.stoppedBy === 'tool-without-execute') {
  const toolCall = first.toolCalls[0];

  const resumed = await agent.generate({
    session,
    messages: [
      {
        role: 'user',
        content: 'Ask for the user name with getUserName, then greet them.',
      },
      {
        role: 'assistant',
        content: [
          {
            type: 'tool-call',
            toolCallId: toolCall.toolCallId,
            toolName: toolCall.toolName,
            input: toolCall.input,
          },
        ],
      },
      {
        role: 'tool',
        content: [
          {
            type: 'tool-result',
            toolCallId: toolCall.toolCallId,
            toolName: toolCall.toolName,
            output: { type: 'json', value: { name: 'Felix' } },
          },
        ],
      },
    ],
  });

  console.log(resumed.text);
}
```

In decoupled flows use `sendToolResults()` and then `drive()`:

```ts
await agent.sendToolResults({
  session,
  results: [
    {
      type: 'tool-result',
      toolCallId: toolCall.toolCallId,
      toolName: toolCall.toolName,
      output: { type: 'json', value: { name: 'Felix' } },
    },
  ],
});

await agent.drive({ session });
```

### MCP servers

```ts
const agent = new HarnessAgent({
  id: 'docs-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  mcpServers: {
    context7: {
      url: 'https://mcp.context7.com/mcp',
      headers: {
        Authorization: `Bearer ${process.env.CONTEXT7_API_KEY}`,
      },
    },
  },
});
```

| Entry key | Description |
| --- | --- |
| `url` | Streamable HTTP endpoint of the remote server. |
| `headers` | Optional static HTTP headers. |
| `deferLoading` | Optional. With native tool search (such as Pi), the server's tools are exposed once discovered; other harnesses ignore it and expose them eagerly. |

Only remote Streamable HTTP servers are supported (not stdio). `mcpServers` can be overridden per turn in `prepareCall`. `headers` may carry credentials such as the bearer token above, so do not log them.

### Tool filtering

```ts
// Allowlist
const agent = new HarnessAgent({
  id: 'weather-only',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  tools: { weather },
  activeTools: ['weather'],
});
```

```ts
// Denylist
const agent = new HarnessAgent({
  id: 'read-only-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  tools: { weather },
  inactiveTools: ['Bash', 'Edit', 'Write'],
});
```

Disabled host tools are omitted from the turn's tool list; disabled built-in tools are filtered natively by the adapter, with engine denial as defense-in-depth.

### Sandbox in tool execution

Host tools receive a restricted session as `experimental_sandbox` (read, write, run commands; cannot stop the sandbox or change its network policy):

```ts
const inspectFile = tool({
  description: 'Read a file from the harness workspace.',
  inputSchema: z.object({
    path: z.string(),
  }),
  execute: async ({ path }, { experimental_sandbox }) => {
    return {
      content: await experimental_sandbox?.readTextFile({ path }),
    };
  },
});
```

### Built-in tool approvals

By default the agent may use all tools without restriction or approval; the built-in tools only reach the in-sandbox filesystem and process, which receive no real credentials. Restrict with a default `status` plus category overrides for `fileReads`, `fileEdits`, and `bashCommands`:

```ts
const agent = new HarnessAgent({
  id: 'guarded-assistant',
  harness: pi,
  world: createWorld(),
  getSandboxSession,
  builtinToolApprovalPolicy: {
    status: 'user-approval',
    overrides: {
      fileReads: {
        status: 'approved',
        rules: [
          { path: '/**/.env*', status: 'denied' },
          { path: '$HOME/.ssh/**', status: 'denied' },
        ],
      },
      fileEdits: {
        status: 'approved',
        rules: [
          { path: '/**/.env*', status: 'denied' },
          { path: '$HOME/.ssh/**', status: 'denied' },
          { path: '$WORKDIR/AGENTS.md', status: 'user-approval' },
        ],
      },
      bashCommands: {
        status: 'user-approval',
        rules: [
          { exact: ['git', 'status'], status: 'approved' },
          { prefix: ['rm'], status: 'denied' },
        ],
      },
    },
  },
});
```

- Status values: `'not-applicable'`, `'approved'`, `'user-approval'`, `'denied'`.
- Rules are evaluated top to bottom and the **last matching rule wins**.
- `fileReads` / `fileEdits` apply only to dedicated built-in file tools, never to shell commands or search tools such as `grep` and `glob`. If `bashCommands` is broadly `'approved'`, or approves commands that can read or write files, those rules cannot be enforced against shell access.
- An override category on a harness without a built-in tool in that category logs a warning at construction and throws on invocation if it is more restrictive than the top-level `status`.

### Host tool approvals

```ts
const agent = new HarnessAgent({
  id: 'weather-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  tools: { weather },
  toolApproval: {
    weather: 'user-approval',
  },
});
```

`needsApproval` on a tool definition is not supported. When approval is required, the response ends with `result.stoppedBy === 'approval'` after a `tool-approval-request` part. Continue with a trailing `tool` message containing `tool-approval-response` parts (`useChat` does this with `addToolApprovalResponse`), or with `agent.sendToolApprovalResponses({ session, responses })` followed by `agent.drive({ session })`.

## Notes

- Stability: harness packages are experimental.
- With `HarnessV1` adapters the V1 API still applies; see [Migrating from V1 to V2](./harness-migration-v1-to-v2.md).
- Distance: MCP here means MCP servers handed to a harness; see anthropic-api-tools-mcp, anthropic-claude-code-extend, openai-agents (consumer side) and openai-apps-sdk (publisher side) for other MCP surfaces.
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/tools (ai@7.1.19, retrieved 2026-12-24)

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness adapters](./harness-adapters.md)
- [Tools and tool calling](../tools-mcp/tools-and-tool-calling.md)
