---
source: https://docs.grok.com/build/agents-window/evals
---

# Run Grok Build in your evals

Use the Grok Build SDK to run Grok Build's agent loop inside your own eval harness. The same agent that powers the Grok Build editor, the Grok Build TUI, and the web app is scriptable from TypeScript, so you can score Grok 4.7 (and other supported models) on your benchmarks.

## Signature / Usage

```bash
npm install @cursor/sdk
```

```bash
export CURSOR_API_KEY="your-key"
```

```typescript
import { Agent } from "@cursor/sdk";

const result = await Agent.prompt(
  "Implement the failing tests in tests/string_utils.test.ts. Do not modify the tests.",
  {
    apiKey: process.env.CURSOR_API_KEY!,
    model: { id: "grok-4.7" },
    local: { cwd: "/path/to/task/checkout" },
  },
);

console.log(result.status);     // "finished" | "error" | "cancelled"
console.log(result.result);     // final assistant text
console.log(result.durationMs); // wall-clock duration
```

Streaming events for transcripts:

```typescript
import { Agent, type SDKMessage } from "@cursor/sdk";

await using agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "grok-4.7" },
  local: { cwd: taskCwd },
});

const run = await agent.send(taskPrompt);
const transcript: SDKMessage[] = [];

for await (const event of run.stream()) {
  transcript.push(event);

  if (event.type === "assistant") {
    for (const block of event.message.content) {
      if (block.type === "text") process.stdout.write(block.text);
    }
  }
  if (event.type === "tool_call" && event.status === "completed") {
    console.log(`[tool] ${event.name}`);
  }
}

const final = await run.wait();
saveTranscript(transcript, final);
```

Evaluating other models:

```typescript
const models = ["grok-4.7", "composer-2.5", "claude-opus-5", "gemini-3.1-pro"];

for (const id of models) {
  const result = await Agent.prompt(taskPrompt, {
    apiKey: process.env.CURSOR_API_KEY!,
    model: { id },
    local: { cwd: taskCwd },
  });

  recordScore(id, scoreTask(result));
}
```

Running tasks in parallel (cloud):

```typescript
import { Agent } from "@cursor/sdk";

async function runTask(task: EvalTask) {
  await using agent = await Agent.create({
    apiKey: process.env.CURSOR_API_KEY!,
    model: { id: "grok-4.7" },
    cloud: {
      repos: [{ url: task.repoUrl, startingRef: task.baseRef }],
    },
  });

  const run = await agent.send(task.prompt);
  const result = await run.wait();

  return {
    taskId: task.id,
    status: result.status,
    branch: result.git?.branches[0]?.branch,
    durationMs: result.durationMs,
  };
}

const results = await Promise.all(tasks.map(runTask));
```

## Options / Props

### Runtimes

| Runtime | What it does | When to use |
| :--- | :--- | :--- |
| **Local** | Runs the agent against a working tree on disk. | Reproducible repo-based tasks where you control the checkout. |
| **Cloud** | Runs in an isolated Grok Build-hosted VM with the repo cloned in. | Parallel runs, untrusted code execution, or harnesses that don't have the repo locally. |

## Notes

- Benchmark authors like Artificial Analysis and SWE-rebench already use it to score Grok Build on their leaderboards.
- Why the SDK: real agent loop (tool calls, file edits, terminal commands, and reasoning run through the same code path as the product); Grok-first, multi-model (any model in Grok Build's catalog works through the same API); local or sandboxed cloud runtime; structured streams and results (typed `SDKMessage` events, per-step deltas, and a final `RunResult` with model, duration, and git info).
- Get an API key from Grok Dashboard → API Keys (https://grok.com/dashboard/api-keys). Service account keys from Team settings (https://grok.com/dashboard/workspace-settings) also work.
- `Agent.prompt()` creates an agent, sends one prompt, waits for the run to finish, and disposes; it's the right primitive for stateless eval tasks. After the run completes, score the working tree with whatever your harness already uses.
- `run.stream()` yields typed events for assistant text, thinking, tool calls (start and completion), and lifecycle status. Final metadata (model, duration, git info) reads off the `Run` after the stream ends. The same harness code evaluates any model; the agent loop, tool schema, prompts, and stream shape stay constant across models. List supported ids with `Cursor.models.list()` (see the SDK reference).
- Cloud: each agent runs in its own VM, so you can parallelize as wide as your rate limits and request pools allow.
- Per-task configuration: custom tool sets via MCP servers inline on `Agent.create()`; named subagents the main agent can spawn; cancellation and timeouts via `run.cancel()` (status becomes `"cancelled"` and partial output stays readable); per-step callbacks with the `onStep` and `onDelta` options on `agent.send()`.
- Privacy and billing: SDK runs follow the same pricing, request pools, and Privacy Mode rules as runs from the IDE and Cloud Agents. Eval traffic is tagged under the SDK label in your team's usage dashboard (https://grok.com/dashboard/usage). To keep eval data out of model training, turn on Privacy Mode for the account or team running the harness.
- Higher rate limits: default API rate limits are tuned for development workloads, not full eval sweeps. For public leaderboards or large internal evals, contact Grok support.
- "Evals" here means running the Grok Build SDK inside your own harness; it is not openai-evals-tuning or anthropic-prompt-eval. The SDK package `@cursor/sdk` is as named in the source and is distinct from the Claude Agent SDK (anthropic-agent-sdk) and OpenAI Agents SDK (openai-agents).
- Source: https://docs.grok.com/build/agents-window/evals (retrieved 2026-12-07)

## Related

- [rollouts-overview.md](./rollouts-overview.md)
