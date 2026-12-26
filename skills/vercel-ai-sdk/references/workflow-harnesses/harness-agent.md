---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/harness-agent
---

# HarnessAgent

`HarnessAgent` is a natively durable AI SDK `Agent` implementation backed by a harness adapter. `generate()` and `stream()` return AI SDK-compatible results while a preconfigured harness runtime powers them across requests, timeouts, and process restarts.

## Signature / Usage

```bash
npm i @ai-sdk/harness @ai-sdk/harness-claude-code @ai-sdk/sandbox-vercel @workflow/world-local @workflow/world-vercel
```

Give the agent a stable `id`, a `world` for durability, and a `getSandboxSession` callback that resolves the sandbox from its `sandboxId`:

```ts
import {
  HarnessAgent,
  type HarnessAgentSandboxSessionResolver,
} from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { createWorld } from '@workflow/world-local';

export const world = createWorld();

export const getSandboxSession: HarnessAgentSandboxSessionResolver = async ({
  sandboxId,
  abortSignal,
  getSandboxTemplate,
}) => {
  try {
    return await resumeVercelNetworkSandboxSession({ sandboxId, abortSignal });
  } catch {
    return createVercelNetworkSandboxSession({
      sandboxId,
      abortSignal,
      template: await getSandboxTemplate(),
    });
  }
};

export const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  world,
  model: 'claude-sonnet-5-5',
  reasoning: 'medium',
  instructions:
    'You are a careful coding assistant. Prefer small changes and explain tradeoffs.',
  getSandboxSession,
});
```

Construct the agent at module scope; it holds configuration, not a live session. With a `world`, `id` registers the agent so background drives in any process can find and run it, and `getSandboxSession` is called lazily whenever a drive needs sandbox access. Set the environment variables for the sandbox and harness credentials (such as `AI_GATEWAY_API_KEY` or provider keys).

`generate()` drains the turn and returns a `GenerateTextResult`:

```ts
const session = await agent.createSession({
  sandboxId: 'my-sandbox',
});

const result = await agent.generate({
  session,
  prompt: 'Create a short TODO.md for this repository.',
});

console.log(result.text);
```

`stream()` returns incremental output:

```ts
const session = await agent.createSession({
  sandboxId: 'my-sandbox',
});

const result = await agent.stream({
  session,
  prompt: 'Create a short TODO.md for this repository.',
});

for await (const part of result.fullStream) {
  if (part.type === 'text-delta') {
    process.stdout.write(part.text);
  }
}
```

## Options / Props

| Setting | Purpose |
| --- | --- |
| `id` | Stable identifier for registering a durable agent (required with `world`). |
| `harness` | Harness adapter instance (e.g. `claudeCode`). |
| `world` | Durable World backend (e.g. `@workflow/world-vercel` or `@workflow/world-local`). |
| `getSandboxSession` | Callback resolving or creating the sandbox session from `{ sandboxId, abortSignal, getSandboxTemplate }`. |
| `model` | Model identifier used by the harness runtime. |
| `reasoning` | Reasoning effort level (`'low'`, `'medium'`, `'high'`, etc.). |
| `providerOptions` | Additional AI SDK provider-specific options forwarded to model requests. |
| `instructions` | System instructions for the agent. |
| `headers` | Additional HTTP headers sent with model requests. |
| `skills` | Reusable skill bundles made available to the harness. |
| `tools` | Host-executed and client-side AI SDK tools. |
| `mcpServers` | Remote Streamable HTTP MCP servers exposed to the harness. |
| `activeTools` / `inactiveTools` | Allowlist or denylist of active built-in and host tool names. |
| `toolsContext` | Host-only per-tool context validated against each tool's `contextSchema`. |
| `runtimeContext` | Host-only runtime context exposed to callbacks and `StepResult`. |
| `callOptionsSchema` / `prepareCall` | Validate serializable call `options` and override per-turn settings. |
| `builtinToolApprovalPolicy` | Approval policy for built-in file reads, file edits, and shell commands. |
| `toolApproval` | Per-tool approval status for host-executed tools. |
| `output` | Structured output specification (`Output.object(...)`, etc.). |
| `stopWhen` | Stop conditions evaluated after non-terminal tool steps. |
| `auth` | Authentication mode (`'auto'`, `'ai-gateway'`, `'direct'`, or custom resolver). |
| `sandboxConfig` | Workspace directory, trust policy, and sandbox lifecycle hooks. |
| `telemetry` | AI SDK telemetry configuration (`TelemetryOptions`). |
| `onStart` ... `onEnd` | Construction-time lifecycle callbacks. |

### Reasoning and provider options

`reasoning` accepts `'provider-default'`, `'none'`, `'minimal'`, `'low'`, `'medium'`, `'high'`, `'xhigh'`, `'max'`; an unsupported concrete value is mapped to the closest supported effort.

`providerOptions` (also overridable in `prepareCall`) targets the underlying model requests, such as AI Gateway routing preferences. Only adapters declaring `capabilities.providerOptions: true` support it; others throw `HarnessCapabilityUnsupportedError`, and non-matching provider namespaces are ignored.

```ts
const agent = new HarnessAgent({
  id: 'routed-assistant',
  harness: openCode,
  world: createWorld(),
  getSandboxSession,
  providerOptions: {
    gateway: {
      order: ['anthropic', 'bedrock'],
    },
  },
});
```

### Harness Options

`providerOptions` attached to a user message (in `generate`, `stream`, `prompt`, or `steer`) or to a host `tool` is passed to the harness adapter under the harness's namespace, regardless of `capabilities.providerOptions`. Adapters ignore namespaces they do not recognize.

```ts
const result = await agent.generate({
  session,
  messages: [
    {
      role: 'user',
      content: 'Reviewer agent: looks good.',
      providerOptions: {
        claudeCode: {
          isSynthetic: true,
          clientComposed: true,
        },
      },
    },
  ],
});
```

### Image inputs

For adapters that support images, include a file part with its `mediaType` in the latest user message:

```ts
import { readFileSync } from 'node:fs';

const result = await agent.generate({
  session,
  messages: [
    {
      role: 'user',
      content: [
        {
          type: 'text',
          text: 'Describe the image in one sentence.',
        },
        {
          type: 'file',
          mediaType: 'image/png',
          data: readFileSync('image.png'),
        },
      ],
    },
  ],
});
```

### Lifecycle callbacks and telemetry

```ts
const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  world,
  getSandboxSession,
  tools: { weather },
  telemetry: {
    functionId: 'coding-assistant',
  },
  onStart: event => console.log('turn started', event.callId),
  onStepStart: event => console.log('step started', event.stepNumber),
  onLanguageModelCallStart: event =>
    console.log('model call started', event.modelId),
  onLanguageModelCallEnd: event =>
    console.log('model call ended', event.finishReason),
  onToolExecutionStart: event =>
    console.log('tool started', event.toolCall.toolName),
  onToolExecutionEnd: event => console.log('tool ended', event.toolOutput.type),
  onStepEnd: step => console.log('step ended', step.stepNumber),
  onEnd: event => console.log('turn ended', event.finishReason),
});
```

Globally registered telemetry integrations (`registerTelemetry(...)`) are picked up unless `telemetry: { isEnabled: false }`. A durable turn spanning several drives or processes is reported once, when it finishes. Callback errors are isolated. Callbacks, `telemetry`, and `stopWhen` are constructor-only.

### Runtime context

```ts
const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  world,
  getSandboxSession,
  runtimeContext: {
    conversationId: 'conversation-123',
    userId: 'user-456',
  },
  telemetry: {
    includeRuntimeContext: {
      conversationId: true,
    },
  },
  onEnd: ({ runtimeContext }) => {
    console.log(runtimeContext.userId);
  },
});
```

Runtime context is excluded from telemetry by default; allowlist top-level properties with `telemetry.includeRuntimeContext`.

### Structured output

Set `output` on the constructor to require typed output on every turn. The specification is converted to JSON Schema for the adapter, the completed response is validated, and the value is returned as `result.output`. With `stream()`, read `result.partialOutputStream` and await `result.output`.

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import { createWorld } from '@workflow/world-local';
import { Output } from 'ai';
import { z } from 'zod';

const agent = new HarnessAgent({
  id: 'recipe-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  output: Output.object({
    schema: z.object({
      recipe: z.object({
        name: z.string(),
        ingredients: z.array(
          z.object({
            name: z.string(),
            amount: z.number(),
            unit: z.enum(['oz', 'fl oz', 'cup', 'gallon']),
          }),
        ),
        steps: z.array(z.string()),
      }),
    }),
  }),
});

const session = await agent.createSession({ sandboxId: sandbox.sandboxId });
const result = await agent.generate({
  session,
  prompt: 'Generate a lasagna recipe.',
});
console.dir(result.output, { depth: Infinity });
```

### Messages and history

The harness session owns its native conversation history. With `messages` or a message-array `prompt`, the trailing `role: 'user'` message is the fresh input and earlier messages are not replayed. A trailing `role: 'tool'` message with `tool-approval-response` or `tool-result` parts continues the paused turn. When a turn is paused (for example by `stopWhen`), an empty array or an array without a trailing user message continues it. In chat routes, persist and resume the session instead of relying on message replay.

### Change settings between turns

`prepareCall` (with `callOptionsSchema`) can override `model`, `reasoning`, `providerOptions`, `instructions`, `skills`, `mcpServers`, `activeTools` / `inactiveTools`, `toolsContext`, `runtimeContext`, and `prompt` / `messages`.

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import { createWorld } from '@workflow/world-local';
import { z } from 'zod';

const agent = new HarnessAgent({
  id: 'multi-profile-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession,
  callOptionsSchema: z.object({
    profile: z.enum(['fast', 'deep']),
  }),
  prepareCall: ({ options, ...settings }) => ({
    ...settings,
    model:
      options.profile === 'fast' ? 'claude-haiku-5-5' : 'claude-sonnet-5-5',
    reasoning: options.profile === 'deep' ? 'high' : 'low',
    instructions:
      options.profile === 'deep'
        ? 'Think carefully and verify edge cases.'
        : 'Answer concisely.',
  }),
});

const result = await agent.generate({
  session,
  prompt: 'Summarize the test suite.',
  options: { profile: 'fast' },
});
```

`prepareCall` may run again when a durable turn resumes in a later drive or when reading the stream, so keep it deterministic and safe to re-run. Overriding `tools` inside it is not supported.

### Stop conditions

```ts
import { stepCountIs } from 'ai';

const agent = new HarnessAgent({
  id: 'budgeted-assistant',
  harness: claudeCode,
  world,
  getSandboxSession,
  stopWhen: stepCountIs(5),
});

let result = await agent.generate({
  session,
  prompt: 'Audit all packages for unused exports.',
});

while (result.stoppedBy === 'stop-condition') {
  result = await agent.generate({
    session,
    messages: [],
  });
}
```

When `stopWhen` triggers, the response ends with `result.stoppedBy === 'stop-condition'` while the turn stays paused in the session log. Calling `generate()` or `stream()` with `messages: []` (or a `useChat` history ending in a `tool` / `assistant` message) continues it.

### Granular session controls

| Method | Effect |
| --- | --- |
| `agent.prompt({ session, prompt, options })` | Appends a prompt to the session log (queued if a turn is running). |
| `agent.steer({ session, prompt })` | Injects a steering message into an active or paused turn. |
| `agent.pause({ session })` / `agent.continue({ session })` | Pauses an open turn at the next safe step boundary and resumes it. |
| `agent.cancel({ session })` | Cancels the running turn. |
| `agent.withdraw({ session, submissionId })` | Withdraws an undelivered submission. |
| `agent.sendToolApprovalResponses({ session, responses })` / `agent.sendToolResults({ session, results })` | Records approval decisions and client tool outputs without starting a drive. |
| `agent.drive({ session })` | Advances the session's durable log. |
| `agent.readStream({ session, start })` | Attaches to the session's durable stream from any process. |

### Resume a durable session

Store `session.sessionId`, `session.sandboxId`, and `session.runId`, and recreate the handle in a later request or process. If a turn is still running in a background drive, reattach with `agent.readStream({ session })`.

```ts
const session = await agent.createSession({
  sessionId: saved.sessionId,
  sandboxId: saved.sandboxId,
  runId: saved.runId,
});

const result = await agent.generate({
  session,
  prompt: 'Now add unit tests for the new helper.',
});
```

### Prepare the sandbox

```ts
const agent = new HarnessAgent({
  id: 'coding-assistant',
  harness: claudeCode,
  world,
  getSandboxSession,
  sandboxConfig: {
    workDir: 'app',
    bootstrapHash: 'v1',
    onBootstrap: async ({ session, workDir }) => {
      await session.run({
        command: 'pnpm install',
        workingDirectory: workDir,
      });
    },
    onSession: async ({ session, sessionWorkDir }) => {
      await session.run({
        command: 'git status --short',
        workingDirectory: sessionWorkDir,
      });
    },
    trustPolicy: {
      workDirAgentInstructions: false,
      workDirAgentSkills: false,
      workDirHarnessSettings: false,
    },
  },
});
```

| `sandboxConfig` key | Meaning |
| --- | --- |
| `workDir` | Working directory inside the sandbox. |
| `onBootstrap` / `bootstrapHash` | Runs once per sandbox (re-runs when `bootstrapHash` changes). |
| `onSession` | Runs once per session before the first turn. |
| `trustPolicy` | Whether repo-checked-in agent instructions (`workDirAgentInstructions`), skills (`workDirAgentSkills`), or harness settings (`workDirHarnessSettings`) in `workDir` are trusted. All default to `false`. |

To avoid reinstalling harness binaries or re-running `onBootstrap` on every new sandbox, pass `await getSandboxTemplate()` from the `getSandboxSession` callback (or `await agent.getSandboxTemplate()` outside the callback) when creating a sandbox. The template captures the adapter's bootstrap recipe and `onBootstrap`, keyed by `bootstrapHash`.

### Non-durable mode

Without `world`, `HarnessAgent` uses `InMemoryWorld` and keeps session state in memory for the lifetime of the process. Persist it with `agent.exportCheckpoint()` after a turn (`evict: true` frees the in-memory state) and restore it with `agent.createSession({ resumeFrom })`.

Exported checkpoints include session store state such as rotated OAuth credentials. Set `WORKFLOW_ENCRYPTION_SECRET` to a 32-byte base64 secret (for example, `openssl rand -base64 32`) so payloads and checkpoints are encrypted at rest; every process that exports or resumes checkpoints must share it.

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';

const agent = new HarnessAgent({
  harness: claudeCode,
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
        template: await getSandboxTemplate(),
      });
    }
  },
});

// First request: create a session, run a turn, and export its checkpoint.
const session = await agent.createSession({
  sandboxId: 'my-sandbox',
});
const first = await agent.generate({
  session,
  prompt: 'Inspect package.json and list the scripts.',
});
console.log(first.text);

const checkpoint = await agent.exportCheckpoint({
  session,
  evict: true,
});
const serialized = JSON.stringify(checkpoint);

// Later request or process: restore the session from the saved checkpoint.
const restored = await agent.createSession({
  sessionId: session.sessionId,
  sandboxId: 'my-sandbox',
  resumeFrom: JSON.parse(serialized),
});
const second = await agent.generate({
  session: restored,
  prompt: 'Now run the test script.',
});
console.log(second.text);
```

## Notes

- Stability: harness packages are experimental.
- Session logs and rotated credentials are stored in the `world`. If the World implementation does not encrypt storage by default, configure encryption on it.
- With `HarnessV1` adapters the V1 API still applies; see [Migrating from V1 to V2](./harness-migration-v1-to-v2.md).
- The stop-condition example is verbatim from the official page and imports `stepCountIs`, which `ai` keeps as a deprecated alias of `isStepCount`.
- Source inconsistency: this page lists `auth` as `'auto'`, `'ai-gateway'`, `'direct'`, or a custom resolver, while the migration guide also lists `'login'` and an object form. The `@ai-sdk/harness` 2.0.14 types accept the modes `'auto'`, `'ai-gateway'`, `'direct'`, `'login'`, an object (`mode`, `provider`, `env`, `readHostUserCredentials`, `onCredentialsRefresh`), or a resolver function.
- Since `@ai-sdk/harness` 2.0.14 the `getSandboxSession` callback also receives `getSandboxTemplate` (type `HarnessAgentSandboxSessionResolver`, exported from `@ai-sdk/harness/agent`). It resolves to `undefined` when neither the harness nor `sandboxConfig.onBootstrap` requires bootstrap preparation (package source).
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/harness-agent (ai@7.1.20, retrieved 2026-12-26)
- Distance: for Claude Code / Codex CLIs themselves see anthropic-claude-code* / anthropic-agent-sdk / openai-codex; for the in-memory loop agent see openai-agents or `ToolLoopAgent` in this skill.

## Related

- [Harnesses overview](./harnesses-overview.md)
- [Migrating from V1 to V2](./harness-migration-v1-to-v2.md)
- [Harness tools](./harness-tools.md)
- [Harness skills](./harness-skills.md)
- [Harness adapters](./harness-adapters.md)
- [Harness UI](./harness-ui.md)
