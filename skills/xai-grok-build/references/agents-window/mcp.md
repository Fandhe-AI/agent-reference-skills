---
source: https://docs.grok.com/build/agents-window/mcp
---

# Model context protocol (MCP)

MCP enables Grok Build to connect to external tools and data sources. Install and manage MCP servers from the Customize page or configure them in `mcp.json`. This page covers the Agents Window; the Terminal UI configures servers in `[mcp_servers]` in `config.toml` and with `grok mcp add` (https://docs.grok.com/build/features/mcp-servers), and also reads `.cursor/mcp.json` for compatibility.

## Signature / Usage

CLI server (Node.js):

```json
{
  "mcpServers": {
    "server-name": {
      "command": "npx",
      "args": ["-y", "mcp-server"],
      "env": {
        "API_KEY": "value"
      }
    }
  }
}
```

CLI server (Python):

```json
{
  "mcpServers": {
    "server-name": {
      "command": "python",
      "args": ["mcp-server.py"],
      "env": {
        "API_KEY": "value"
      }
    }
  }
}
```

Remote server:

```json
// MCP server using HTTP or SSE - runs on a server
{
  "mcpServers": {
    "server-name": {
      "url": "http://localhost:3000/mcp",
      "headers": {
        "API_KEY": "value"
      }
    }
  }
}
```

Remote server with static OAuth:

```json
{
  "mcpServers": {
    "oauth-server": {
      "url": "https://api.example.com/mcp",
      "auth": {
        "CLIENT_ID": "your-oauth-client-id",
        "CLIENT_SECRET": "your-client-secret",
        "scopes": ["read", "write"]
      }
    }
  }
}
```

Static OAuth redirect URLs:

```text
https://www.cursor.com/agents/mcp/oauth/callback
http://localhost:8787/callback
```

Config interpolation:

```json
{
  "mcpServers": {
    "local-server": {
      "command": "python",
      "args": ["${workspaceFolder}/tools/mcp_server.py"],
      "env": {
        "API_KEY": "${env:API_KEY}"
      }
    }
  }
}
```

```json
{
  "mcpServers": {
    "remote-server": {
      "url": "https://api.example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${env:MY_SERVICE_TOKEN}"
      }
    }
  }
}
```

Static OAuth with environment variables:

```json
{
  "mcpServers": {
    "oauth-server": {
      "url": "https://api.example.com/mcp",
      "auth": {
        "CLIENT_ID": "${env:MCP_CLIENT_ID}",
        "CLIENT_SECRET": "${env:MCP_CLIENT_SECRET}"
      }
    }
  }
}
```

Returning an image from an MCP server tool:

```javascript
const RED_CIRCLE_BASE64 = "/9j/4AAQSkZJRgABAgEASABIAAD/2w...";
// ^ full base64 clipped for readability

server.tool("generate_image", async (params) => {
  return {
    content: [
      {
        type: "image",
        data: RED_CIRCLE_BASE64,
        mimeType: "image/jpeg",
      },
    ],
  };
});
```

## Options / Props

### Transports

| Transport | Execution environment | Deployment | Users | Input | Auth |
|:----------------|:----------|:------------|:---------------|:----------------|:----------------|
| **`stdio`** | Local | Grok Build manages | Single user | shell command | Manual |
| **`SSE`** | Local/Remote | Deploy as server | Multiple users | URL to an SSE endpoint | OAuth |
| **`Streamable HTTP`** | Local/Remote | Deploy as server | Multiple users | URL to an HTTP endpoint | OAuth |

### Protocol and extension support

| Feature | Support | Description |
| :-- | :-- | :-- |
| **Tools** | Supported | Functions for the AI model to execute |
| **Prompts** | Supported | Templated messages and workflows for users |
| **Resources** | Supported | Structured data sources that can be read and referenced |
| **Roots** | Supported | Server-initiated inquiries into URI or filesystem boundaries |
| **Elicitation** | Supported | Server-initiated requests for additional information from users |
| **Apps (extension)** | Supported | Interactive UI views returned by MCP tools |

### STDIO server configuration

| Field | Required | Description | Examples |
|:------|:---------|:------------|:---------|
| **type** | Yes | Server connection type | `"stdio"` |
| **command** | Yes | Command to start the server executable. Must be available on your system path or contain its full path. | `"npx"`, `"node"`, `"python"`, `"docker"` |
| **args** | No | Array of arguments passed to the command | `["server.py", "--port", "3000"]` |
| **env** | No | Environment variables for the server | `{"API_KEY": "${env:api-key}"}` |
| **envFile** | No | Path to an environment file to load more variables | `".env"`, `"${workspaceFolder}/.env"` |

### Static OAuth fields (`auth`)

| Field | Required | Description |
|:------|:---------|:------------|
| **CLIENT\_ID** | Yes | OAuth 2.0 Client ID from the MCP provider |
| **CLIENT\_SECRET** | No | OAuth 2.0 Client Secret (if the provider uses confidential clients) |
| **scopes** | No | OAuth scopes to request. If omitted, Grok Build will use `/.well-known/oauth-authorization-server` to discover `scopes_supported` |

### Interpolation syntax (fields: `command`, `args`, `env`, `url`, `headers`)

| Syntax | Meaning |
| --- | --- |
| `${env:NAME}` | environment variables |
| `${userHome}` | path to your home folder |
| `${workspaceFolder}` | project root (the folder that contains `.cursor/mcp.json`) |
| `${workspaceFolderBasename}` | name of the project root |
| `${pathSeparator}` and `${/}` | OS path separator |

## Notes

- MCP Apps: Grok Build supports the MCP Apps extension; MCP tools can return interactive UI along with standard tool output. If a host cannot render app UI, the same tool still works through normal MCP responses.
- Install: browse the Grok Build Marketplace (https://cursor.com/marketplace) with one-click install from **Customize** ("Add to Grok Build" authenticates with OAuth), or configure `mcp.json`. Community servers are at cursor.directory. Team admins can distribute servers through a team marketplace.
- Static OAuth is for providers that give a fixed Client ID, require whitelisting a redirect URL (e.g. Figma, Linear), or don't support OAuth 2.0 Dynamic Client Registration. Web and Grok Build Agents use `https://www.cursor.com/agents/mcp/oauth/callback`; the desktop app uses `http://localhost:8787/callback`. Register both if users authenticate from both. The server is identified via the OAuth `state` parameter. To keep an OAuth app that allows only the desktop redirect URL, set a static `CLIENT_ID` in `auth`.
- `envFile` is only available for STDIO servers; for remote servers use config interpolation.
- Extension API: programmatic registration with `vscode.cursor.mcp.registerServer()` (https://docs.grok.com/build/agents-window/extension-api).
- Locations: project `.cursor/mcp.json`; global `~/.cursor/mcp.json` (editor and Grok Build TUI). Hosted Cloud Agents don't read `~/.cursor/mcp.json`; they use servers configured at cursor.com/agents and your team's servers. Self-hosted workers use those too, plus command (stdio) servers bundled in the worker's local plugins and command and loopback URL servers in the worker's own `~/.cursor/mcp.json`.
- Authentication: environment variables for keys and tokens; OAuth uses the authorization code flow with PKCE, reads protected resource metadata (RFC 9728) and the resource indicator (RFC 8707); dynamic client registration registers a public client with no secret. Expired tokens renew via refresh token; if the server returns `expires_in` and no refresh token, sign in again. If your provider issues refresh tokens only for a scope such as `offline_access`, add it to `auth.scopes`.
- Enterprise: Team MCP distribution under **Dashboard > Plugins & MCPs** (available to Cloud Agents; **Run connectors only on members' computers** keeps them off Cloud Agents; only team admins can edit a Team MCP server; link a standalone server to the Default team marketplace via **Add to** > **Team marketplace**). MCP allowlist (Team Settings > MCP Configuration): command entries (local `stdio` by command pattern), URL entries (remote HTTP/SSE), and tool allowlists (empty allows all tools). Network controls for local command servers: Allow all, Allowlist, Deny all, No sandbox. Admins can allow User MCP extensions; the User MCP Network Denylist can block destinations.
- Using MCP in chat: tools listed under `Available Tools` are used when relevant, including in Plan Mode. Approval is asked by default and follows the same Run Modes as terminal commands (in Auto-review, allowlisted MCP tools run immediately and others go through the classifier).
- Security: verify the source, review permissions, limit API keys, audit code for critical integrations.
- Debug: Output panel (`Cmd+Shift+U` / `Ctrl+Shift+U`), select "MCP Logs". Cloud Agents keep their own MCP sign-ins separate from your machine; log out on the server's **Cloud** row in Customize. Toggle servers in **Customize**. For npm-based servers, remove the server, clear the npm cache, and re-add to update.
- Real-world examples: Xcode integration (Xcode 26.3+) and the Web Development guide (Linear, Figma, browser tools).
- The source text still contains Cursor names, URLs and paths (`.cursor/mcp.json`, cursor.com, `vscode.cursor.mcp.registerServer()`).
- Distinct from Claude Code MCP, OpenAI Codex MCP, and OpenCode MCP configuration; this page describes Grok Build only. The protocol itself is covered by the mcp-spec skill.
- Source inconsistency: the STDIO server configuration table marks `type` (`"stdio"`) as required, while the source's STDIO examples (Node.js, Python, and config interpolation) omit `type`. The source does not say when `type` may be omitted; both are reproduced as written, and adding `"type": "stdio"` matches the table.
- Source: https://docs.grok.com/build/agents-window/mcp (retrieved 2026-12-07)

## Related

- [MCP install links](./mcp-install-links.md)
- [Customize](./customize.md)
- [Run modes](./run-modes.md)
- [Plugins](./plugins.md)
