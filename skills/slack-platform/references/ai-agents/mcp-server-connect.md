---
source:
  - https://docs.slack.dev/ai/slack-mcp-server/connect-to-harnesses
  - https://docs.slack.dev/ai/slack-mcp-server/connect-to-claude
  - https://docs.slack.dev/ai/slack-mcp-server/connect-to-cursor
---

# Connect clients to the Slack MCP server

Agent harnesses connect with OAuth through a Slack app you supply; Claude Desktop, the Slack plugin for Claude Code and Cursor's published setup need no app of your own.

## Signature / Usage

App preparation:

1. Create or reuse an app in app settings.
2. Under **Agents**, enable **Slack Model Context Protocol (MCP) Server**.
3. Under **OAuth & Permissions**, set the [user scopes](./mcp-server.md) for the tools you need and add redirect URLs `http://localhost` and `http://127.0.0.1`.
4. Copy **Client ID** and **Client Secret** from **Basic Information**.

Claude Code with your own app:

```sh
claude mcp add --transport http \
  --client-id YOUR_SLACK_APP_CLIENT_ID --client-secret --callback-port 3118 \
  slack https://mcp.slack.com/mcp
```

Codex CLI:

```sh
read -rs SLACK_CLIENT_SECRET
codex mcp add slack --url https://mcp.slack.com/mcp \
  --oauth-client-id YOUR_SLACK_APP_CLIENT_ID \
  --oauth-client-secret "$SLACK_CLIENT_SECRET"
```

`~/.codex/config.toml`, to match the registered redirect URL:

```toml
[mcp_servers.slack]
url = "https://mcp.slack.com/mcp"

[mcp_servers.slack.oauth]
client_id = "YOUR_SLACK_APP_CLIENT_ID"
callback_url = "http://localhost:3118/callback"
```

Pi (after `pi install npm:pi-mcp-adapter` and a restart), `~/.pi/agent/mcp.json`:

```json
{
    "mcpServers": {
        "slack": {
            "url": "https://mcp.slack.com/mcp",
            "auth": "oauth",
            "oauth": {
                "clientId": "YOUR_SLACK_APP_CLIENT_ID",
                "clientSecret": "YOUR_SLACK_APP_CLIENT_SECRET",
                "redirectUri": "http://localhost:3118/callback"
            }
        }
    }
}
```

Cursor manual setup (**Cursor Settings** > **MCP** tab):

```json
{
  "mcpServers": {
    "slack": {
      "url": "https://mcp.slack.com/mcp",
      "auth": {
        "CLIENT_ID": "YOUR_SLACK_APP_CLIENT_ID"
      }
    }
  }
}
```

## Options / Props

### Settings every client needs

| Setting | Value |
| --- | --- |
| URL | `https://mcp.slack.com/mcp` |
| Transport | Streamable HTTP (no SSE) |
| Authentication | OAuth with the app's client ID and secret |
| Redirect URL | `http://localhost` or `http://127.0.0.1`, matching the app |

### Sign in

| Client | Action |
| --- | --- |
| Codex | `codex mcp login slack` |
| Claude Code | `/mcp`, then select the Slack server |
| Pi | `/mcp-auth slack` |
| Claude Desktop | **Customize** > **Connectors** > **+**, add **Slack**, finish OAuth (no own app needed) |

### Troubleshooting

| Symptom | Check |
| --- | --- |
| "Server doesn't support dynamic client registration" | Configure a pre-registered client ID and secret; a harness that can only self-register cannot connect |
| OAuth does not complete | Redirect URL host (`localhost` and `127.0.0.1` differ), exact port/path, admin approval, app is internal or Marketplace |
| Connection shows inactive | Client ID and secret, admin approval |
| Slack tools missing | Required user token scopes (sign in again after adding), admin MCP restrictions |

## Notes

- A redirect URL registered without port or path accepts any port and path on that host.
- Do not commit the client secret; prefer an environment variable or prompt. The Codex CLI stores it as `client_secret` in its config file, so keep that file private.
- Workspaces requiring app approval need an admin to approve the app before authorization.
- The Cursor source page publishes a fixed client ID for its manual setup; it is replaced by a placeholder here. Take the published value from the [Cursor page](https://docs.slack.dev/ai/slack-mcp-server/connect-to-cursor) if you are not using your own app.

## Related

- [Slack MCP server](./mcp-server.md)
- [Call the server from your app](./mcp-server-develop.md)
