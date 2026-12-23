# Remote Server Installation

Cloud-hosted Figma MCP server setup. Recommended for the broadest feature set including write-to-canvas, diagram generation, and design system search.

## Signature / Usage

Server URL: `https://mcp.figma.com/mcp` (HTTP transport)

### Claude Code

Preferred: install the plugin (includes the server settings and Figma's skills):

```bash
claude plugin install figma@claude-plugins-official
```

Then restart Claude Code if it is running, type `/plugin`, go to the Installed tab, select the `figma` server, press Enter twice to start signing in, and click Allow access.

Manual setup (does not install Figma's skills). Run one of the following. By default, Claude Code adds the server to the current project only:

```bash
claude mcp add --transport http figma https://mcp.figma.com/mcp
```

To make it available in all your projects, add `--scope user` instead:

```bash
claude mcp add --scope user --transport http figma https://mcp.figma.com/mcp
```

After adding manually, start a new session, type `/mcp`, select figma, and choose Authenticate.

Caution: if `claude plugin install` fails, your organization may have blocked plugin installation (for all plugins or for the Figma plugin). Contact your Claude administrator, or add the server manually with `claude mcp add` (this does not install Figma's skills).

### Cursor

```
# Preferred: in chat
/add-plugin figma
```

Or use the deep-link installer, then authenticate when prompted. This doesn't install Figma's skills or rules.

If the link does not open Cursor, add a custom MCP server in Cursor Settings → Tools & MCP, save, then click Connect next to Figma:

```json
{
  "mcpServers": {
    "figma": {
      "url": "https://mcp.figma.com/mcp"
    }
  }
}
```

### VS Code

```json
{
  "inputs": [],
  "servers": {
    "figma": {
      "url": "https://mcp.figma.com/mcp",
      "type": "http"
    }
  }
}
```

Open Command Palette (`⌘ Shift P`) → select MCP configuration (user or workspace) → paste the JSON above → click Start → authorize access.

### Codex

```bash
codex mcp add figma --url https://mcp.figma.com/mcp
```

Or via app: Plugins → + → Install Figma, then authenticate. Two routes: the Figma plugin in the Codex app (includes skills), or the Codex CLI (`codex mcp add`, no skills).

### Xcode

Requires Xcode 27 beta. Xcode supports the remote server only.

1. One-click setup adds the Figma plugin to Xcode
2. Next to the Figma plugin, click Sign in… and allow access

Manual setup: Xcode Settings → Intelligence → install an agent if needed → Plug-ins → Add plug-in → Add from URL → `https://github.com/figma/mcp-server-guide` → choose the Figma Plug-in → Sign in….

### Other clients

Add a new MCP server using the HTTP transport and the URL `https://mcp.figma.com/mcp`, then sign in to Figma when prompted.

## Notes

- Authentication uses Figma OAuth; authorization is triggered on first use
- Remote server supports all tools including `create_new_file`, `generate_diagram`, `use_figma`, `upload_assets`, and others marked remote-only
- See [Tools and Prompts](./tools-and-prompts.md) for the full list of remote-only tools
- Source: https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/ (fetched 2026-12-24)

## Related

- [Desktop Server Installation](./desktop-server-installation.md)
- [Tools and Prompts](./tools-and-prompts.md)
- [Write to Canvas](./write-to-canvas.md)
