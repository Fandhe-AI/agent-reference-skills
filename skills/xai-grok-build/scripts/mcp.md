---
source: https://docs.grok.com/build/features/mcp-servers
---

# MCP servers

Add, list, remove, and diagnose MCP servers for the `grok` TUI with `grok mcp`.

## Signature / Usage

### Add a server

Adapted (not in the official docs): the header is single-quoted so the shell does not expand `${API_TOKEN}` and write the secret into the config; Grok expands it at load time.

```bash
# Local stdio server; everything after -- is the server command
grok mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem /path/to/dir

# Remote server over HTTP (OAuth handled automatically)
grok mcp add --transport http linear https://mcp.linear.app/mcp

# Remote server with a static auth header (--header is repeatable)
grok mcp add --transport http api https://mcp.example.com/mcp --header 'Authorization: Bearer ${API_TOKEN}'
```

> **Warning**: keep the token in an environment variable, as with `${API_TOKEN}` above; Grok expands `${VAR}` so secrets stay out of the config file.

### Add a server to the repository (project scope)

Pass `--scope project` to `grok mcp add`; it writes `.grok/config.toml` in the current directory.

### List, remove, and diagnose

`grok mcp list` shows configured servers, `grok mcp remove <name>` deletes one, and `grok mcp doctor [name]` diagnoses configuration and connectivity. `list` and `doctor` take `--json` for machine-readable output.

```text
grok mcp list
grok mcp remove <name>
grok mcp doctor [name]
```

### Add the Xcode MCP bridge

```bash
grok mcp add xcode-tools -- xcrun mcpbridge
```

### Show every loaded server and its origin

```text
grok inspect [--json]
```

## Notes

- Source: https://docs.grok.com/build/features/mcp-servers (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/integrations/xcode (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/cli/reference (retrieved 2026-12-07)
- Servers that require OAuth trigger a browser flow on first use; tokens are stored under `~/.grok/mcp_credentials.json`.
- For stdio servers that start but fail to connect, Grok captures stderr to `~/.grok/logs/mcp/<server>.stderr.log`. Cold-start `npx` servers may need a higher `startup_timeout_sec`.
- Plugin and marketplace management uses `grok plugin` (`list`, `install`, `uninstall`, `update`, `enable`, `disable`, `details`, `validate`) and `grok plugin marketplace` (`list`, `add`, `remove`, `update`); the official CLI reference gives no further examples, so none are listed here.
- These are Grok Build's MCP settings (`~/.grok/config.toml`, `.grok/config.toml`), separate from Claude Code, OpenAI Codex and OpenCode MCP configuration (see the anthropic-claude-code-extend, openai-codex and opencode-usage skills). Grok also loads `~/.claude.json`, `.cursor/mcp.json`, and project `.mcp.json` files.
- Adapted from the official docs: `--header` is single-quoted so `${API_TOKEN}` reaches Grok unexpanded; the official double-quoted form is expanded by the shell first.

## Related

- [MCP servers](../references/terminal-features/mcp-servers.md)
- [Plugins and marketplaces](../references/terminal-features/plugins-marketplaces.md)
- [CLI reference](../references/terminal-ui/cli-reference.md)
