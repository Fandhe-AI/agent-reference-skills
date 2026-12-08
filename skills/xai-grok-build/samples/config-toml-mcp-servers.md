---
source: https://docs.grok.com/build/features/mcp-servers
---

# Terminal UI MCP servers (grok mcp / config.toml)

Add stdio and remote MCP servers to the Terminal UI with `grok mcp add` or by declaring them in `~/.grok/config.toml`.

## Signature / Usage

Adapted (not in the official docs): the header is single-quoted so the shell does not expand `${API_TOKEN}` and write the secret into the config; Grok expands it at load time.

```bash
# Local stdio server; everything after -- is the server command
grok mcp add filesystem -- npx -y @modelcontextprotocol/server-filesystem /path/to/dir

# Remote server over HTTP (OAuth handled automatically)
grok mcp add --transport http linear https://mcp.linear.app/mcp

# Remote server with a static auth header (--header is repeatable)
grok mcp add --transport http api https://mcp.example.com/mcp --header 'Authorization: Bearer ${API_TOKEN}'
```

Declare servers directly in `~/.grok/config.toml`:

```toml
[mcp_servers.filesystem]
command = "npx"
args = ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/dir"]
env = { API_KEY = "${MY_API_KEY}" }   # ${VAR} expands at load time
startup_timeout_sec = 30              # default 30
tool_timeout_sec = 6000               # default 6000

[mcp_servers.linear]
url = "https://mcp.linear.app/mcp"
headers = { "x-mcp-session-id" = "{{session_id}}" }
```

## Notes

- `grok mcp list` shows configured servers, `grok mcp remove <name>` deletes one, and `grok mcp doctor [name]` diagnoses configuration and connectivity; `list` and `doctor` take `--json`.
- Pass `--scope project` to `grok mcp add` to write `.grok/config.toml` in the current directory; a project server with the same name as a user one replaces it entirely.
- Grok expands `${VAR}` (and `${VAR:-default}`) in `url`, `command`, `args`, `env`, and `headers`, so secrets can stay in the environment.
- Cold-start `npx` servers may need a higher `startup_timeout_sec`. Servers are namespaced as `<server>__<tool>`.
- Grok Build is a separate product from Claude Code, OpenAI Codex, and OpenCode; it additionally reads `~/.claude.json`, `.cursor/mcp.json`, and project `.mcp.json` below `config.toml` in priority.
- Source: https://docs.grok.com/build/features/mcp-servers (retrieved 2026-12-07)
- Adapted from the official docs: `--header` is single-quoted so `${API_TOKEN}` reaches Grok unexpanded; the official double-quoted form is expanded by the shell first.

## Related

- [Sandbox and permissions config](./sandbox-permissions-config.md)
- [mcp-servers reference](../references/terminal-features/mcp-servers.md)
- [settings-toml-models-mcp reference](../references/terminal-ui/settings-toml-models-mcp.md)
