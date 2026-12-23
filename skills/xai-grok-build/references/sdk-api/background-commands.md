---
source: https://docs.grok.com/build/agents-window/sdk/background-commands
---

# Background commands

When a local [TypeScript SDK](https://docs.grok.com/build/agents-window/sdk/typescript) or [Python SDK](https://docs.grok.com/build/agents-window/sdk/python) agent starts a command in the background, such as a dev server or a long migration, the command keeps running after the run that started it ends. It belongs to the agent, so a later `send()` on the same agent can still reach it. Close the agent to stop it.

## Signature / Usage

### Keep a command running across runs

Hold on to the agent object and send each turn through it. The first run below starts a dev server. The second run checks that server and runs a smoke test against it.

```typescript customLanguage="javascriptXAI"
import { Agent } from "@cursor/sdk";

const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd() },
});

try {
  const start = await agent.send("Start the dev server in the background.");
  await start.wait();

  const check = await agent.send("Check the dev server's output, then run the smoke test.");
  await check.wait();
} finally {
  agent.close();
}
```

```python customLanguage="pythonWithoutSDK"
import os

from cursor_sdk import Agent, LocalAgentOptions

with Agent.create(
    model="composer-2.5",
    api_key=os.environ["CURSOR_API_KEY"],
    local=LocalAgentOptions(cwd=os.getcwd()),
) as agent:
    agent.send("Start the dev server in the background.").wait()
    agent.send("Check the dev server's output, then run the smoke test.").wait()
```

The `finally` block and the `with` block close the agent even when a run fails. In TypeScript, `await using` does the same when the block ends:

```typescript
await using agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: { cwd: process.cwd() },
});
```

## Options / Props

> [!NOTE]
> SDK 1.7.0 and later
>
> This behavior starts in `@cursor/sdk` 1.7.0 and `cursor-sdk` 1.7.0. In earlier versions, the end of a run stopped the background commands that run started.

### How long a background command runs

| Event | Background command |
| :--- | :--- |
| Its run finishes | Keeps running |
| Its run is [cancelled](https://docs.grok.com/build/agents-window/sdk/typescript#cancelling-a-run) | Keeps running |
| A later `send()` on the same agent | Keeps running, and that run can stop it or write to it |
| `agent.close()` or `await using` | Stops at once, also during a run |
| `process.exit()`, an uncaught error, or Ctrl-C | Stops |
| `SIGKILL` | Keeps running |

A foreground command that moves to the background after its timeout gets the same lifetime.

#### A script that doesn't close its agent

In Node.js, a running background command keeps your process from exiting. A script that never closes its agent stays up until the command ends. Call `agent.close()` when you're done with the agent.

A Python script still exits. When the interpreter exits, the default client closes the bridge, which closes its agents and stops their commands.

#### Commands that close doesn't stop

If the process is killed with `SIGKILL`, or the command ignores `SIGTERM` while the process exits, the command keeps running. On Windows, the same is true when another process ends yours, for example with `taskkill`.

A process that a command leaves behind after the command itself ends, such as a server started with `some-server &`, isn't tracked by the agent. `close()` doesn't stop it, and it keeps your script running until it ends.

### Which commands this covers

Each open agent has its own background commands. Two agents in the same folder can't stop or write to each other's commands.

These commands end with their run instead:

- Commands that a [`Task` subagent](https://docs.grok.com/build/agents-window/sdk/typescript#subagents) starts.
- Commands from a `send()` after you've closed the agent.

[Agent.prompt()](https://docs.grok.com/build/agents-window/sdk/typescript#agentprompt) closes its agent before it returns, so a background command it starts stops when that call finishes.

### FAQ

**Does the agent hear when a background command exits?**

No. The SDK sends no event when a background command exits. To check on one, have a later run of the same agent read its output.

**Can I resume the agent to reach its background commands?**

`Agent.resume()` returns a new agent object, and the new object doesn't reach the commands the earlier one started. Keep using the agent object whose runs started the command.

**Does agent.reload() stop background commands?**

No. `agent.reload()` reloads the agent's configuration and leaves its background commands running.

**Does this apply to Cloud Agents?**

No. This page covers local agents. A [Cloud Agent](../cloud-agents/overview.md) runs in its own VM.

## Notes

- Source: https://docs.grok.com/build/agents-window/sdk/background-commands (retrieved 2026-12-23)

## Related

- [sdk-api index](./README.md)
