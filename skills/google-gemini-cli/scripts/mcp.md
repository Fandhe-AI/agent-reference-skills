---
source: https://geminicli.com/docs/tools/mcp-server/
---

# MCP Server Management

Commands for adding, listing, removing, enabling, and disabling MCP servers with `gemini mcp`.

## Signature / Usage

### Add a server

```bash
gemini mcp add [options] <name> <commandOrUrl> [args...]
```

Options: `-s, --scope` (user or project, default project), `-t, --transport` (stdio, sse, http), `-e, --env`, `-H, --header`, `--timeout`, `--trust`, `--description`, `--include-tools`, `--exclude-tools`.

### Add a stdio server

```bash
# Basic syntax
gemini mcp add [options] <name> <command> [args...]

# Example: Adding a local server
gemini mcp add -e API_KEY=123 -e DEBUG=true my-stdio-server /path/to/server arg1 arg2 arg3

# Example: Adding a local python server
gemini mcp add python-server python server.py -- --server-arg my-value
```

### Add an HTTP server

```bash
# Basic syntax
gemini mcp add --transport http <name> <url>

# Example: Adding an HTTP server
gemini mcp add --transport http http-server https://api.example.com/mcp/

# Example: Adding an HTTP server with an authentication header
gemini mcp add --transport http --header "Authorization: Bearer abc123" secure-http https://api.example.com/mcp/
```

### Add an SSE server

```bash
# Basic syntax
gemini mcp add --transport sse <name> <url>

# Example: Adding an SSE server
gemini mcp add --transport sse sse-server https://api.example.com/sse/

# Example: Adding an SSE server with an authentication header
gemini mcp add --transport sse --header "Authorization: Bearer abc123" secure-sse https://api.example.com/sse/
```

### List servers

```bash
gemini mcp list
```

### Remove a server

```bash
gemini mcp remove <name>
```

```bash
gemini mcp remove my-server
```

### Enable or disable a server

```bash
gemini mcp enable <name> [--session]
gemini mcp disable <name> [--session]
```

### Store a GitHub token for the GitHub MCP server example

```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="github_pat_..."
```

In a session: `/mcp list`, `/mcp reload`, `/mcp enable <name>`, `/mcp disable <name>`.

## Notes

- `--trust` bypasses all tool call confirmation prompts; use it only for servers you control.
- Replace the example tokens (`abc123`, `github_pat_...`) with your own and do not commit them.
- `stdio` servers show as "Connected" only if the current folder is trusted.
- Enablement state is stored in `~/.gemini/mcp-server-enablement.json`.
- These are Gemini CLI's MCP commands, not Claude Code, OpenAI Codex, or OpenCode MCP configuration.
- Source: https://geminicli.com/docs/tools/mcp-server/ (v0.72.1); https://geminicli.com/docs/cli/tutorials/mcp-setup/ (v0.72.1)

## Related

- [extensions.md](./extensions.md)
- [cli-flags.md](./cli-flags.md)
