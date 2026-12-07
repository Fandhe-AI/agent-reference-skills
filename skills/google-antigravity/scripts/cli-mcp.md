---
source: https://antigravity.google/docs/mcp
---

# MCP Servers

Commands to add, list, enable, disable, and remove Model Context Protocol servers with `agy mcp`, and to set up Google credentials for MCP servers.

## Signature / Usage

### Open the interactive MCP manager

Inside an `agy` session:

```text
/mcp
```

### Add an MCP server

> **Warning**: `agy mcp add` writes to `~/.gemini/config/mcp_config.json` and adds or updates the named server. The token and header values below are source placeholders; never commit real credentials.

```bash
# Add a local stdio server (use -- before server arguments that start with -)
agy mcp add -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_xxx github -- npx -y @modelcontextprotocol/server-github

# Add a remote Streamable HTTP server with a custom header
agy mcp add --type http -H "Authorization: Bearer YOUR_API_TOKEN" my-remote-server https://api.example.com/mcp/
```

### Manage servers from the shell

```text
agy mcp add [flags] <name> <commandOrUrl> [args...]
agy mcp remove <name>
agy mcp list
agy mcp enable <name>
agy mcp disable <name>
```

> **Warning**: `agy mcp remove` deletes the server entry from `mcp_config.json`. Use `agy mcp disable <name>` to keep the configuration.

### Set up Google Application Default Credentials for an MCP server

Required when a server entry sets `authProviderType` to `"google_credentials"`:

```bash
gcloud auth application-default login
```

If you previously logged in, ensure your quota project is set:

```bash
gcloud auth application-default set-quota-project {QUOTA_PROJECT}
```

## Options / Props

`agy mcp add` flags (placed before `<name>`):

| Flag | Description |
| --- | --- |
| `-t`, `--type <stdio\|http>` | Transport type (`stdio` by default). Targets starting with `http://` or `https://` are detected as `http` automatically. |
| `-e`, `--env <KEY=value>` | Set an environment variable for a local `stdio` server (repeatable). |
| `-H`, `--header <Key: Value>` | Attach an HTTP request header to a remote `http` server (repeatable; accepts `Key: Value` or `Key=Value`). |
| `--` | Stop flag parsing so commands or arguments starting with `-` are passed to the `stdio` server executable. |

## Notes

- Config files: global `~/.gemini/config/mcp_config.json`, workspace `<workspace>/.agents/mcp_config.json`. Remote servers must use the Streamable HTTP transport; the legacy HTTP+SSE transport and the `httpUrl` / `sseUrl` fields are not supported.
- The `agy mcp` subcommand lines in the second block are the documented subcommand table rows, shown as plain text rather than a runnable script.
- Antigravity's MCP configuration (`mcp_config.json`, `mcpServers`, `serverUrl`) differs from the host configuration of Claude Code (`.mcp.json`), OpenAI Codex, and OpenCode; see anthropic-claude-code-extend, openai-codex, and opencode-usage for those products. The protocol itself is covered by mcp-spec.
- Source: https://antigravity.google/docs/mcp (retrieved 2026-12-07)

## Related

- [MCP](../references/customize/mcp.md)
- [MCP configuration](../references/customize/mcp-config.md)
- [MCP servers in the SDK](../references/sdk/mcp-servers.md)
- [CLI flags and subcommands](../references/cli/reference-flags-subcommands.md)
