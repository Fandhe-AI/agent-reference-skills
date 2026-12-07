---
source: https://geminicli.com/docs/tools/mcp-server
---

# gemini mcp commands

Manage MCP server configurations from the shell (`gemini mcp add|list|remove|enable|disable`) instead of editing `settings.json` manually.

## Signature / Usage

### Adding a server (`gemini mcp add`)

The `add` command configures a new MCP server in your `settings.json`. Based on the scope (`-s, --scope`), it will be added to either the user config `~/.gemini/settings.json` or the project config `.gemini/settings.json` file.

```bash
gemini mcp add [options] <name> <commandOrUrl> [args...]
```

- `<name>`: A unique name for the server.
- `<commandOrUrl>`: The command to execute (for `stdio`) or the URL (for `http`/`sse`).
- `[args...]`: Optional arguments for a `stdio` command.

Adding an stdio server (the default transport for running local servers):

```bash
# Basic syntax
gemini mcp add [options] <name> <command> [args...]

# Example: Adding a local server
gemini mcp add -e API_KEY=123 -e DEBUG=true my-stdio-server /path/to/server arg1 arg2 arg3

# Example: Adding a local python server
gemini mcp add python-server python server.py -- --server-arg my-value
```

Adding an HTTP server (streamable HTTP transport):

```bash
# Basic syntax
gemini mcp add --transport http <name> <url>

# Example: Adding an HTTP server
gemini mcp add --transport http http-server https://api.example.com/mcp/

# Example: Adding an HTTP server with an authentication header
gemini mcp add --transport http --header "Authorization: Bearer abc123" secure-http https://api.example.com/mcp/
```

Adding an SSE server (Server-Sent Events):

```bash
# Basic syntax
gemini mcp add --transport sse <name> <url>

# Example: Adding an SSE server
gemini mcp add --transport sse sse-server https://api.example.com/sse/

# Example: Adding an SSE server with an authentication header
gemini mcp add --transport sse --header "Authorization: Bearer abc123" secure-sse https://api.example.com/sse/
```

### Listing servers (`gemini mcp list`)

Displays each server's name, configuration details, and connection status. This command has no flags.

```bash
gemini mcp list
```

Example output:

```sh
✓ stdio-server: command: python3 server.py (stdio) - Connected
✓ http-server: https://api.example.com/mcp (http) - Connected
✗ sse-server: https://api.example.com/sse (sse) - Disconnected
```

### Removing a server (`gemini mcp remove`)

```bash
gemini mcp remove <name>
```

Example:

```bash
gemini mcp remove my-server
```

This will find and delete the "my-server" entry from the `mcpServers` object in the appropriate `settings.json` file based on the scope (`-s, --scope`).

### Enabling/disabling a server (`gemini mcp enable`, `gemini mcp disable`)

Temporarily disable an MCP server without removing its configuration, or re-enable a previously disabled server.

```bash
gemini mcp enable <name> [--session]
gemini mcp disable <name> [--session]
```

The same commands are available as slash commands during an active session: `/mcp enable <name>` and `/mcp disable <name>`.

## Options / Props

### `gemini mcp add` flags

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `-s, --scope` | string | `"project"` | Configuration scope (user or project). |
| `-t, --transport` | string | `"stdio"` | Transport type (stdio, sse, http). |
| `-e, --env` | string | — | Set environment variables (for example, `-e KEY=value`). |
| `-H, --header` | string | — | Set HTTP headers for SSE and HTTP transports (for example, `-H "X-Api-Key: abc123" -H "Authorization: Bearer abc123"`). |
| `--timeout` | number | — | Set connection timeout in milliseconds. |
| `--trust` | boolean | — | Trust the server (bypass all tool call confirmation prompts). |
| `--description` | string | — | Set the description for the server. |
| `--include-tools` | string | — | A comma-separated list of tools to include. |
| `--exclude-tools` | string | — | A comma-separated list of tools to exclude. |

### `gemini mcp remove` flags

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `-s, --scope` | string | `"project"` | Configuration scope (user or project). |

### `gemini mcp enable` / `disable` flags

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--session` | boolean | — | Apply change only for this session (not persisted to file). |

## Notes

- For security, `stdio` MCP servers (those using the `command` property) are only tested and displayed as "Connected" by `gemini mcp list` if the current folder is trusted. If the folder is untrusted, they will show as "Disconnected". Use `gemini trust` to trust the current folder.
- Disabled servers appear in `/mcp` status as "Disabled" but won't connect or provide tools. Enablement state is stored in `~/.gemini/mcp-server-enablement.json`.
- `gemini mcp` is the Gemini CLI command; it is distinct from the MCP management commands of Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/mcp-server (v0.72.1, retrieved 2026-12-07)

## Related

- [MCP server configuration](./mcp-server-configuration.md)
- [MCP status and troubleshooting](./mcp-status-troubleshooting.md)
