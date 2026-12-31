---
source:
  - https://docs.slack.dev/ai/slack-mcp-server
  - https://docs.slack.dev/ai/mcp-overview
  - https://docs.slack.dev/other-ai-integrations
---

# Slack MCP server

A Slack-hosted MCP server that lets AI apps search, message and manage Slack content on behalf of an authorized user.

## Signature / Usage

Send JSON-RPC 2.0 over Streamable HTTP to:

```
https://mcp.slack.com/mcp
```

## Options / Props

### Connection and identity

| Item | Value |
| --- | --- |
| Transport | Streamable HTTP; SSE connections unsupported |
| Dynamic Client Registration | Unsupported |
| Client identity | A registered Slack app with a fixed app ID, hardcoded by the client (an existing app can be reused) |
| Eligible apps | Marketplace apps and internal apps only; unlisted apps are refused |
| Auth | Confidential OAuth with the app's `client_id` and `client_secret`; PKCE is available for desktop clients |
| Authorization endpoint (user token) | `https://slack.com/oauth/v2_user/authorize` |
| Token endpoint (user token) | `https://slack.com/api/oauth.v2.user.access` |
| Metadata discovery | `https://mcp.slack.com/.well-known/oauth-protected-resource`, `https://mcp.slack.com/.well-known/oauth-authorization-server` (for RFC 8414 capable clients) |

### Tools: user token scopes and rate limits

Limits match the equivalent Web API methods and apply per tool or action type.

| Tool | Scopes | Rate limit |
| --- | --- | --- |
| Search messages/channels | `search:read.public`, `search:read.private`, `search:read.mpim`, `search:read.im` | Messages & files: special (see [assistant.search.context](https://docs.slack.dev/reference/methods/assistant.search.context)); channels: Tier 2 |
| Search files | `search:read.files` | Special (as above) |
| Read files | `files:read` | Tier 4 |
| Search emoji | `emoji:read` | Tier 2 |
| Search users | `search:read.users` | Tier 2 |
| Send message | `chat:write` | Special (see [chat.postMessage](https://docs.slack.dev/reference/methods/chat.postmessage)) |
| Schedule message | `chat:write` | Tier 3 |
| Read a channel / thread | `channels:history`, `groups:history`, `mpim:history`, `im:history` | Tier 3 |
| Create conversation/channel | `channels:write` (public), `groups:write` (private), `im:write` (DM), `mpim:write` (group DM) | Tier 2 |
| Add reactions | `reactions:write` | Tier 3 |
| Get reactions | `reactions:read` | Tier 3 |
| Pin / unpin a message | `pins:write` | Tier 2 |
| List pins | `pins:read` | Tier 2 |
| Canvas create / update | `canvases:read`, `canvases:write` | Create Tier 2, update Tier 3 |
| Read a canvas | — | Tier 3 / Tier 4 |
| Read a user profile | `users:read`, `users:read.email` | Tier 4 |
| List channel members | `channels:read`, `groups:read`, `mpim:read` | Tier 4 |
| List user channels | `channels:read`, `groups:read`, `im:read`, `mpim:read` | Tier 2 |
| Upload a file | `files:write` | Tier 4 |
| Lists (create/read/update) | `lists:read`, `lists:write` | Tier 2 / Tier 3 |
| List to-dos | `todos:read` | Tier 3 |
| Create / update a to-do | `todos:write` | Create Tier 2, update Tier 3 |
| Search Salesforce records | `channels:read`, `groups:read` | Tier 2 |
| Find a record's channel | `channels:read`, `groups:read` | Tier 2 |
| Find a channel's record | `channels:read`, `groups:read` | Tier 3 |
| Create a record channel | `channels:write`, `groups:write` | Tier 2 |

Tier values: Tier 2 = 20+ per minute, Tier 3 = 50+ per minute, Tier 4 = 100+ per minute.

### Tool behavior

| Area | Behavior |
| --- | --- |
| User channel listing | Filter by type, name prefix and workspace; paginated; full, names-only or IDs-only output; archived channels included by default |
| Pins | Pin and unpin are unavailable in Slack Connect channels |
| File upload | Two steps: `slack_get_file_upload_url` (then POST the bytes to the signed URL), then `slack_complete_file_upload`; the file stays invisible until step two |
| Lists | Columns addressed by display name or internal key; typed columns including `select`/`multi_select` |
| To-do dates | Unix timestamp, date (`2026-09-10`), local datetime (`2026-09-10 17:00:00`) or RFC 3339 with offset; dates without offset use the user's timezone (the `todos.*` Web API methods take only Unix timestamps) |
| To-do output | Markdown rather than JSON; overdue pending items are tagged `[OVERDUE]` |

## Notes

- Workspace admins approve and manage MCP client integrations.
- If the app restricts allowed IP ranges, MCP requests from other addresses are rejected; allowlist the MCP client's addresses.
- Audit MCP activity through the [audit logs](https://docs.slack.dev/reference/audit-logs-api/methods-actions-reference). Be cautious when combining several MCP servers, since connected clients gain access to Slack data.
- Salesforce tools require the user to have connected Salesforce to Slack. They act as that user, never edit Salesforce records (creating a record channel does link it), and send returned data to the connected MCP client.
- Turning Salesforce tools off: disconnecting Salesforce (user or org admin), uninstalling the client's app (removes all MCP access), turning off Salesforce channels for an object type (this only stops channel creation for that type), or restricting the channel scopes under app approval.
- Slackbot can also act as an MCP client for your own server; see [Slackbot MCP client](./mcp-client.md). MCP splits into host, client (one-to-one with a server) and server.
- Other AI integration routes: [workflow steps with AI](https://docs.slack.dev/ai/workflow-ai-integration) for Workflow Builder, and Agentforce agents with [custom Slack actions](./agentforce-slack-actions.md).
- To query Slack data through an API without an AI client, use the [Real-time Search API](https://docs.slack.dev/apis/web-api/real-time-search-api).

## Related

- [Connect MCP clients](./mcp-server-connect.md)
- [Call the server from your app](./mcp-server-develop.md)
