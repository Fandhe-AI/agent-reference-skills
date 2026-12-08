---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/per-user-connections
---

# Run MCP connectors as the signed-in user

On Grok Build hosting, a `cursorAccount: true` MCP connection defaults to `credentials: "shared"`. Every turn calls the MCP server through the deployment's service account. Set `credentials: "individual"` to run a connector as the signed-in person whose message started the turn instead.

## Signature / Usage

Put each Grok Build account connection in `bot/mcp-connections/` and set `credentials: "individual"` on the servers that must act as the message sender.

```typescript
// bot/mcp-connections/linear.ts
import { defineConnection } from "@grok/agent-sdk/connections";

export default defineConnection({
  cursorAccount: true,
  credentials: "individual",
  servers: ["Linear"],
});
```

An agent can combine individual and shared connections in separate files:

```typescript
// bot/mcp-connections/docs.ts
import { defineConnection } from "@grok/agent-sdk/connections";

export default defineConnection({
  cursorAccount: true,
  credentials: "shared",
  servers: ["Notion"],
});
```

Connect in Slack: enable `toolApprovals: true` on `slackChannel` (or spread `buildToolApprovalEvents` into `events`) so the channel can post Link Account prompts and Connect cards and handle **Connected** and **Cancel** clicks:

```typescript
// bot/channels/slack.ts
import { slackChannel } from "@grok/agent-sdk/channels/slack";

export default slackChannel({
  toolApprovals: true,
});
```

## Options / Props

| Aspect | Shared (`"shared"`, default) | Individual (`"individual"`) |
| - | - | - |
| Whose account runs calls | The deployment's service account | The signed-in person who sent the message |
| Who connects it | Agent Owners and team admins | Each team member connects their own account (when enabled for the team) |
| Unattended turns | Supported | Refused; never falls back to a shared account |

## Notes

- Per-user connections are available to teams where Grok Build has enabled the feature, and require `@grok/agent-sdk` `0.7.0` or newer.
- Declaration rules: `credentials` works only with `cursorAccount: true` under `bot/mcp-connections/`; non-`cursorAccount` connections and `bot/host-connections/` reject it. An individual connection must list `servers` by name as they appear in Grok Build's MCP settings (for example, `["Linear"]`); omitting `servers` or passing `"*"` is rejected. If an agent declares any individual connection, every shared `cursorAccount: true` connection in that agent must also list `servers` by name. On `0.7.0`, Grok Build enforces this rule only at deploy; `0.7.1` also catches it during `agent-sdk validate`. An individual connection can't set `advertiseTools: true` or the model-side options that require it (`tools`, `disallowedTools`, `effects`, and `optional`). Server tools can't call an individual connection through `ctx.host.mcp`, because host calls run without a turn user.
- On the deployment's page in Deployed Agents (https://grok.com/dashboard/cloud-agents/deployed-agents), MCP connectors are split into **Shared** and **Individual** sections. Only the agent's Owners and team admins can authorize or disconnect shared connectors. On teams where per-user connections are enabled, each team member sees their own status for each individual server and can connect their own account there before chatting in Slack or the hosted playground.
- Each sender's Slack account must be linked to a Grok Build account on the deployment's team. An unlinked person gets a message visible only to them with a **Link Account** button pointing to https://grok.com/dashboard/integrations. When the agent requests authorization for a server a linked person hasn't connected yet, a Connect card visible only to them offers **Connect \<connection>**, **Connected**, and **Cancel** buttons; **Connected** starts a follow-up turn using their own account, **Cancel** continues without that server. In a shared thread, each person sees and settles only their own Connect prompt. If a turn fails because the server isn't connected and no Connect card appears, connect the server in the deployment's **Individual** section and ask again.
- No fallback to a shared account: an individual connection runs a call only when Grok Build verifies the signed-in user for that turn. Any MCP server declared on an individual connection is withheld from shared sign-in on the same deployment, even if a shared connection lists that server too.
- Only turns started by a verified team member carry a user identity: hosted Slack messages from a linked team member, and hosted playground or HTTP session requests authenticated with a personal Grok Build account. Turns without a signed-in user can't call individual connections: service-account API key requests (carry no user identity), unattended triggers (schedules, reminders, webhooks for GitHub, GitLab, Bitbucket, PagerDuty and custom webhooks, and evals), and Microsoft Teams turns (Teams doesn't link senders to Grok Build accounts yet).
- Local runs (`agent-sdk dev` and `agent-sdk serve`) don't sign turn users. Use a shared `cursorAccount: true` connection or Host MCP OAuth during local development, and test per-user connections on Grok Build hosting.
- This is Agent SDK (`@grok/agent-sdk`) MCP behavior, distinct from MCP in Claude Code, OpenAI Codex, and OpenCode.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/per-user-connections (retrieved 2026-12-07)

## Related

- MCP connections (https://docs.grok.com/build/agents-window/agent-sdk/reference/connections; added to this skill in a later split PR)
- [Host MCP OAuth](./guide-mcp-oauth.md)
- Access (https://docs.grok.com/build/agents-window/agent-sdk/reference/access; added to this skill in a later split PR)
- [Slack agents](./guide-slack.md)
