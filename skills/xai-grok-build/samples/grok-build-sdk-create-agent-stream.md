---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# Grok Build TypeScript SDK create agent and stream events

Create a local or cloud agent with `@cursor/sdk`, send a prompt, and stream its events.

## Signature / Usage

```bash
npm install @cursor/sdk
```

Local agent, streaming raw events:

```typescript
import { Agent } from "@cursor/sdk";

const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd() },
});

const run = await agent.send("Summarize what this repository does");

for await (const event of run.stream()) {
  console.log(event);
}
```

Cloud agent:

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  cloud: {
    repos: [{ url: "https://github.com/your-org/your-repo", startingRef: "main" }],
    autoCreatePR: true,
  },
});
```

Handle events by type and follow up on the same agent:

```typescript
const run = await agent.send("Find the bug in src/auth.ts");

for await (const event of run.stream()) {
  switch (event.type) {
    case "assistant":
      for (const block of event.message.content) {
        if (block.type === "text") process.stdout.write(block.text);
      }
      break;
    case "thinking":
      process.stdout.write(event.text);
      break;
    case "tool_call":
      console.log(`[tool] ${event.name}: ${event.status}`);
      break;
    case "status":
      console.log(`[status] ${event.status}`);
      break;
  }
}

// Follow-up on the same agent. Conversation state from the previous
// run is loaded automatically.
const run2 = await agent.send("Fix it and add a regression test");
await run2.wait();
```

One-shot prompt:

```typescript
const result = await Agent.prompt("What does the auth middleware do?", {
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd() },
});
```

## Notes

- Requires Node.js 22.13 or later and `CURSOR_API_KEY`; the runtime is chosen by passing `local` or `cloud`.
- "Local" means a local agent loop and filesystem; all inference uses Grok Build's hosted models.
- The default local agent runs tool calls without approval in headless mode; gate them with hooks or `local.sandboxOptions.enabled: true`.
- Package and variable names keep their published `@cursor/sdk` / `CURSOR_API_KEY` names. This SDK is separate from the Claude Agent SDK and OpenAI Agents SDK.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- [Cloud Agents API create agent and run](./cloud-agents-api-create-run.md)
- [typescript-create-agent reference](../references/sdk-api/typescript-create-agent.md)
- [typescript-stream-events reference](../references/sdk-api/typescript-stream-events.md)
