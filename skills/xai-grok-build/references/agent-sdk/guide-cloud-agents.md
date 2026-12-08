---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/cloud-agents
---

# Cloud Agents

The `cursor-cloud-agents` extension lets an Agent SDK agent hand coding work to Grok Build cloud agents. A cloud agent works in a repository checkout and pushes branches and pull requests while your agent keeps talking to the person.

## Signature / Usage

### Mount it

```typescript
// bot/extensions/cloud.ts
import cursorCloudAgents from "@grok/agent-sdk/extensions/cursor-cloud-agents";

export default cursorCloudAgents({
  cloud: {
    repos: [{ url: "https://github.com/acme/api", startingRef: "main" }],
    autoCreatePR: true,
  },
});
```

### Read a result from your code

Your own code, such as a tool or a reminder, can launch a cloud agent with `launchCloudAgent` and read it back with `getCloudAgent`. When the agent has stopped and its latest run finished, `result` holds the final answer of that run.

```typescript
import { getCloudAgent } from "@grok/agent-sdk/extensions/cursor-cloud-agents";

const agent = await getCloudAgent(agentId);
if (agent.status === "finished" && agent.result !== undefined) {
  const report = JSON.parse(agent.result);
}
```

## Options / Props

| Option | What it controls |
| - | - |
| `cloud` | Launch defaults for repositories, environment, and pull request behavior. |
| `cloud.repos` | The repositories the agent may hand work to, each with a default branch or pull request. Without it, launches run with no repository, so secrets in `cloud.envVars` never reach a repository you didn't list. |
| `cloud.teamMcpServers` | Up to 50 team MCP server names that launched agents may use, matched case-insensitively. Omit it to allow every team server the account can use. Personal servers and `cloud.mcpServers` aren't filtered. |
| `model` | The model launched agents run. Omit it to use the account default. |
| `apiKey` | A Grok Build API key to launch with instead of the host's own. |

## Notes

- Launches run under the host's signed-in account (`agent-sdk login`, `CURSOR_API_KEY`, or `CURSOR_SERVICE_ACCOUNT_KEY`) and spend its cloud-agent budget.
- With the extension mounted, the agent can launch a cloud agent on a repository or pull request, check its status, read its conversation and edits, steer or stop it, and list the agents it launched. A bundled skill teaches the model when to delegate and how to write a brief a cloud agent can act on alone.
- Each caller can only see and steer the cloud agents they launched. If every caller uses the same bearer token, the extension treats them all as one person; use authored auth (see the Channels reference) to keep callers apart.
- When a cloud agent the conversation launched stops, the extension wakes that conversation once, with a message giving the agent id and status and telling the model to call `cloud__get`, which returns the agent's `result` (the final answer of its latest run).
- On Grok Build hosting the wake comes when the agent's run stops, including a run someone else cancels. If the wake does not reach the conversation, the extension retries every minute, up to 10 times. Nothing polls the agent; if no wake comes, ask the bot to check with `cloud__get`. A stop in the middle of a turn does not wake the conversation yet. The extension stops waiting for a wake after 24 hours.
- No wake happens for launches off Grok Build hosting, launches from a mount that sets its own `apiKey`, launches with `envVars`, or launches Grok Build hosting cannot watch; the launch result says `watching: false`.
- An errored or expired run has no `result`. Ask the agent to end with its report or its JSON, and parse `result`.
- `getCloudAgent` does not check who launched the agent. Pass only ids that your code launched, never an id that a model chose.
- `launchCloudAgent` takes an optional `agentId`, a `bc-<uuid>`; when omitted, the extension makes one. To retry a launch that timed out or failed, pass the same `agentId` again; the extension returns an existing agent only when this principal launched it through the extension. A launch with `cloud.envVars` cannot take an `agentId`.
- To remove a capability such as sending follow-ups, mount the extension as a directory and disable that tool (see "Adjust a mounted extension" in the Extensions reference).
- These are Grok Build cloud agents, distinct from Claude Code on the web, OpenAI Codex cloud, and OpenCode.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/cloud-agents (retrieved 2026-12-07)

## Related

- Extensions reference (https://docs.grok.com/build/agents-window/agent-sdk/reference/extensions; added to this skill in a later split PR)
- Channels reference (https://docs.grok.com/build/agents-window/agent-sdk/reference/channels; added to this skill in a later split PR)
- [Self-improvement](./guide-improve.md)
