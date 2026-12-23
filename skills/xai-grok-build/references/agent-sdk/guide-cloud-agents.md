---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/cloud-agents
---

# Cloud Agents

The `cursor-cloud-agents` extension lets an Agent SDK agent hand coding work to
Grok Build cloud agents. A cloud agent works in a repository checkout and pushes
branches and pull requests while your agent keeps talking to the person.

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

Launches use the mount's `apiKey` when set. Otherwise they use the host's
Grok Build client: the signed-in account (`agent-sdk login`, `CURSOR_API_KEY`, or
`CURSOR_SERVICE_ACCOUNT_KEY`), or on Grok Build hosting the deployment's pod
identity when no key is bound or the deployment opted into pod tokens. Launches
spend that account's cloud-agent budget.

## Options / Props

### What the agent can do

With the extension mounted, the agent can launch a cloud agent on a repository
or pull request, check its status, read its conversation and edits, steer or
stop it, and list the agents it launched. A bundled skill teaches the model when
to delegate and how to write a brief a cloud agent can act on alone.

Each caller can only see and steer the cloud agents they launched. If every
caller uses the same bearer token, the extension treats them all as one person.
Use [authored auth](./reference-channels.md) to keep callers
apart.

When a cloud agent the conversation launched stops, the extension wakes that
conversation once. The wake message gives the agent id and its status, and
tells the model to call `cloud__get`. That tool returns the agent's `result`,
the final answer of its latest run.

On Grok Build hosting, the wake comes when the agent's run stops. This includes a
run that someone else cancels. If the wake does not reach the conversation,
the extension tries again every minute, up to 10 times. You configure nothing
for this.

Nothing polls the agent. If no wake comes, ask the bot to check the agent with
`cloud__get`. A stop in the middle of a turn does not wake the conversation
yet. The extension stops waiting for a wake after 24 hours.

Some launches get no wake: launches off Grok Build hosting and launches from a mount
that sets its own `apiKey`. A launch that Grok Build hosting cannot watch also gets
no wake. For these launches, the launch result says `watching: false`. Ask the
bot to check the agent when you need its result.

### Read a result from your code

Your own code, such as a tool or a reminder, can launch a cloud agent with
`launchCloudAgent` and read it back with `getCloudAgent`. When the agent has
stopped and its latest run finished, `result` holds the final answer of that
run. An errored or expired run has no `result`. Ask the agent to end with its
report or its JSON, and parse `result`.

```typescript
import { getCloudAgent } from "@grok/agent-sdk/extensions/cursor-cloud-agents";

const agent = await getCloudAgent(agentId);
if (agent.status === "finished" && agent.result !== undefined) {
  const report = JSON.parse(agent.result);
}
```

`getCloudAgent` does not check who launched the agent. Pass only ids that your
code launched, never an id that a model chose.

`launchCloudAgent` takes an optional `agentId`, a `bc-<uuid>` whose UUID is
version 1 to 5 or 7. Any other id fails before a request is sent. When you omit
it, the extension makes one. To retry a launch that timed out or failed, pass
the same `agentId` again. If the first launch created the agent, you get that
agent back and no second agent starts. The extension returns an existing agent
only when this principal launched it through the extension.

### Read artifacts

Cloud agents save screenshots, videos, and logs under `/opt/cursor/artifacts`.
Your agent can list them with the `artifacts` tool and inspect bytes locally
with `download_artifact`, which writes into the session workspace and can also
tag the file into your agent's durable [artifact store](./reference-artifacts.md).

From host code, call `listCloudAgentArtifacts`, `downloadCloudAgentArtifact`,
or `cloudAgentArtifactViewerUrl`:

```typescript
import {
  cloudAgentArtifactViewerUrl,
  downloadCloudAgentArtifact,
  listCloudAgentArtifacts,
} from "@grok/agent-sdk/extensions/cursor-cloud-agents";

const artifacts = await listCloudAgentArtifacts(agentId);
for (const artifact of artifacts) {
  // Link artifact.viewerUrl in PR comments and check summaries.
  console.log(artifact.path, artifact.viewerUrl);
}

const file = await downloadCloudAgentArtifact(agentId, "artifacts/demo.png");
const viewerUrl = cloudAgentArtifactViewerUrl(agentId, "artifacts/demo.png");
```

Link `viewerUrl` in pull request comments and check runs rather than pasting
presigned download URLs. Presigned download URLs expire after 15 minutes, while
`viewerUrl` is a durable authenticated link on `cursor.com`.

`downloadCloudAgentArtifact` fetches bytes from the presigned object-storage
URL returned by the Grok Build API. On Grok Build hosting, deployments that download
artifact bytes need that storage host allowed by their
[egress policy](./deployment.md); listing artifacts and
building `viewerUrl` only contact the Grok Build API.

### Configure it

| Option | What it controls |
| - | - |
| `cloud` | Launch defaults for repositories, environment, and pull request behavior. |
| `cloud.env` | Where launched agents run (`cloud`, `pool`, or `machine`). Set `{ type: "cloud", id: "<uuid>" }` to pin a saved cloud environment instead of `cloud.repos`. |
| `cloud.repos` | The repositories the agent may hand work to, each with a default branch or pull request. Without `cloud.repos` or a configured environment, launches run with no repository and wait for approval by default, so secrets in `cloud.envVars` never reach an unlisted repository. |
| `environments` | One or more saved cloud environment UUIDs that `cloud__launch` may target through `environment_id`. Can be configured alongside `cloud.repos`; each launch picks either an environment or a repository, not both. |
| `cloud.teamMcpServers` | Up to 50 team MCP server names that launched agents may use, matched case-insensitively. Omit it to allow every team server the account can use. Personal servers and `cloud.mcpServers` aren't filtered. |
| `model` | The model launched agents run. Omit it to use the account default. |
| `apiKey` | A Grok Build API key to launch with instead of the host's own. |

### Adjust it

To remove a capability such as sending follow-ups, mount the extension as a
directory and disable that tool. See
[Adjust a mounted extension](./reference-extensions.md).

## Notes

- Changed in 0.8.2 (per the [changelog](./changelog.md)): `launchCloudAgent` accepts `agentId` together with `cloud.envVars`, and on Grok Build hosting launches with `cloud.envVars` also arm a stop watch. Earlier releases did not.
- These are Grok Build cloud agents, distinct from Claude Code on the web, OpenAI Codex cloud, and OpenCode.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/cloud-agents (retrieved 2026-12-23)

## Related

- [Extensions reference](./reference-extensions.md)
- [Channels reference](./reference-channels.md)
- [Self-improvement](./guide-improve.md)
