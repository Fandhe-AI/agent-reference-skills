---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/linear
---

# Linear agents

A Linear agent wakes when someone creates an issue in your Linear
workspace. Your hook picks the issues the agent takes on, and each one
gets its own session.

Connect Linear to your Grok Build team under Integrations in the
[Grok Dashboard](https://grok.com/dashboard), then
[deploy the agent](./deployment.md) to Grok Build hosting. The events arrive
through that connection, so you don't register a webhook in Linear or
store a signing secret. A deploy fails with an error that names the
missing connection until your team has connected a workspace.

Linear events are available to teams where Grok Build has enabled the feature.

## Signature / Usage

### Triage a new issue

When someone files a ticket in the `WEB` team, the agent starts a turn
with the ticket's identifier, title, and description. Its answer lands in
a new session on the `linear` channel, which
`agent-sdk session list --prod --slug <slug>` shows.

```typescript
// bot/channels/linear.ts
import { linearChannel } from "@grok/agent-sdk/channels/linear";

export default linearChannel({
  onIssueCreated: async (event, { send }) => {
    const { identifier, title, description } = event.issue;
    // The whole workspace's issues arrive here, so pick your team's.
    if (!identifier.startsWith("WEB-")) {
      return;
    }
    // `send` starts a model turn in a new session.
    await send(`Triage ${identifier}: ${title}\n\n${description ?? ""}`, {
      title: `${identifier} ${title}`,
    });
  },
});
```

The channel delivers every new issue that the Linear integration can see
in the workspace, private Linear teams included, and your hook is the only
filter. Returning without calling `send` skips the issue, and no session
starts.

## Options / Props

### Read the ticket during the turn

The event carries the issue as it was filed. To read its comments, search
earlier tickets, or write an answer back, give the agent a Linear
connector. The model can then look the ticket up by the identifier in its
message.

```typescript
// bot/mcp-connections/linear.ts
import { defineConnection } from "@grok/agent-sdk/connections";

export default defineConnection({
  cursorAccount: true,
  servers: ["Linear"],
  advertiseTools: true,
});
```

This connector is separate from the integration that delivers events. Add
Linear under MCP in the Grok Dashboard, then connect it on the
deployment's page, as
[Use an OAuth server from a hosted agent](./guide-mcp-oauth.md)
describes.

### Events

`onIssueCreated(event, args)` is the channel's only hook. `args` holds the
same [handler arguments](./reference-channels.md) a
custom channel route gets, such as `send` and `host`.

| Field | Holds |
| - | - |
| `eventId` | Linear's ID for this delivery |
| `issue.identifier` | The team key and number, such as `WEB-412` |
| `issue.title` | The issue's title |
| `issue.description` | The issue's text, when it has any |
| `issue.teamId`, `issue.url` | The team's ID and the issue's link, when Linear sends them |

### Test locally

Run `agent-sdk dev` and post an issue-created event to the channel. The
session appears in the playground.

```bash
curl -X POST http://127.0.0.1:3000/<slug>/v1/channels/linear \
  -H 'content-type: application/json' \
  -d '{
    "eventId": "234d1a4e-b617-4388-90fe-adc3633d6b72",
    "eventType": "issue.created",
    "organizationId": "0f3e5c1a-7d7b-4b0e-9a55-2f8f4c1f6d21",
    "issue": {
      "id": "7c2a9f0e-41d3-4f6b-8a57-b3e1d9c0a412",
      "identifier": "WEB-412",
      "title": "Checkout fails when a gift card covers the whole order",
      "description": "Since Monday these orders fail with an error page."
    }
  }'
```

The route answers loopback requests only, so nobody can post an event to a
deployment.

### Other hosts

On your own server, Linear has to call the agent itself. Create a webhook
in Linear and receive it on a [custom channel](./guide-webhooks.md) whose
[auth policy](./reference-channels.md) is
`hmacSignatureAuth()` on the `Linear-Signature` header. That route gets
Linear's own webhook body, with `type`, `action`, and `data`, instead of
the event above.

## Notes

- This is the Agent SDK's own Linear channel and connector (`@grok/agent-sdk`), distinct from Linear integrations of Claude Code, OpenAI Codex, and OpenCode.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/linear (retrieved 2026-12-23)

## Related

- [Overview](./overview.md)
