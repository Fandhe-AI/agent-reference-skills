---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/mcp-oauth
---

# Connect a private MCP server with OAuth

Host MCP OAuth lets the machine running your agent authorize a remote MCP server without putting tokens in your source or workspace.

## Signature / Usage

### Use a private MCP tool locally

Declare the server and authorize it once in the browser.

```typescript
// bot/mcp-connections/inventory.ts
import { defineConnection } from "@grok/agent-sdk/connections";

export default defineConnection({
  url: "https://mcp.example.com/inventory",
  oauth: true,
  advertiseTools: true,
});
```

```bash
agent-sdk mcp oauth inventory
```

### Keep privileged tools behind a wrapper

The model never sees a connection under `bot/host-connections/`. A server tool reaches it through `ctx.host.mcp` and exposes one narrow operation.

```typescript
// bot/host-connections/inventory.ts
import { defineConnection } from "@grok/agent-sdk/connections";

export default defineConnection({
  url: "https://mcp.example.com/inventory",
  oauth: true,
  tools: ["lookup_stock"],
});
```

```typescript
// bot/tools/get_stock.ts
import { defineTool } from "@grok/agent-sdk/tools";
import { z } from "zod";

export default defineTool({
  description: "Read stock for one approved region.",
  inputSchema: z.object({
    sku: z.string(),
    region: z.enum(["us-east", "us-west"]),
  }),
  async execute(input, ctx) {
    const result = await ctx.host.mcp.callTool(
      "inventory",
      "lookup_stock",
      input
    );
    return {
      ok: result.isError !== true,
      stock: result.structuredContent ?? null,
    };
  },
});
```

## Options / Props

Choose where credentials live:

| Connection | Credentials live in | Use it when |
| - | - | - |
| `cursorAccount: true` | Grok Build's backend | You connected the server in the Grok Dashboard |
| `cursorAccount: true` with `credentials: "individual"` | Grok Build's backend (per user) | Each person should run tools under their own account ([Per-user MCP connections](./guide-per-user-connections.md)) |
| `url` with `oauth: true` | The serve host | The serve host should own access |
| `url` with `headers` | Your secrets | The server takes an API key or bearer token |

## Notes

- The filename is the connection name. If you change the server URL, run `mcp oauth` again.
- Connect on first use: without a prior `mcp oauth`, the first call to the server pauses the turn, and the playground shows **Connect**. Finish the browser flow, and the call retries in the running process.
- A turn waits for Connect only when a person can click it: a playground or HTTP chat turn, or a Slack message when the channel shows Connect through `slackChannel({ toolApprovals: true })` or `buildToolApprovalEvents` in `events`. The wait stops after 10 minutes or when the turn is interrupted.
- Schedules, reminders, webhooks, evals, and Slack channels without Connect don't wait. A required connection fails the call with `Reconnect <connection>`, and an `optional` one is skipped, even in the playground. Authorize those ahead of time with `mcp oauth`.
- Tokens from `mcp oauth` stay on the machine that authorized them. For a Grok Build-hosted agent, add the server under MCP in the Grok Dashboard, reach it through a `cursorAccount: true` connection, and connect it from Deployed Agents (https://grok.com/dashboard/cloud-agents/deployed-agents). Anyone who can use the agent can use that connection, so narrow its `servers` list.
- Host OAuth can't share a connection with per-session `auth`, which gives each caller its own downstream identity.
- Follow the `agent-sdk-mcp-auth` skill, then run `agent-sdk mcp oauth <connection>`.
- These are Agent SDK (`@grok/agent-sdk`) MCP connections, distinct from MCP configuration in Claude Code, OpenAI Codex, and OpenCode, and from the Claude Agent SDK or OpenAI Agents SDK.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/mcp-oauth (retrieved 2026-12-07)

## Related

- MCP connections (https://docs.grok.com/build/agents-window/agent-sdk/reference/connections; added to this skill in a later split PR)
- [Per-user MCP connections](./guide-per-user-connections.md)
- [Slack agents](./guide-slack.md)
