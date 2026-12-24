---
source: https://dev.meta.ai/docs/muse-code/extending#mcp-servers
---

# Add an MCP server

Declare a stdio MCP server in `mcp_servers` and sign in to remote servers with OAuth.

## Signature / Usage

```json
{ "mcp_servers": {
    "my-tools": { "transport": "stdio", "command": "my-mcp-server", "args": [] }
} }
```

Sign in to or out of a remote server:

```bash
muse mcp login <server>
muse mcp logout <server>
```

## Notes

- Each server takes `transport` (`stdio` with `command`, `args`, `env`; or `streamable_http` with `url`, `headers`), plus `enabled` and `mode`. `mode` defaults to `required`, which aborts the run if the server fails to start; use `optional` to skip with a warning.
- `${VAR}` interpolation is supported and `MUSE_SESSION_ID` is passed to `stdio` servers. Run `/mcp` for a live inventory.
- MCP tools are not sandboxed: only connect servers you trust.
- Sign-ins done in another terminal are picked up without a restart. The example goes in the Muse Code settings file, not in Claude Code settings (anthropic-claude-code-extend), Codex config (openai-codex) or OpenCode config (opencode-usage). Changelog 1.4.0 adds that trusted project `.mcp.json` files also load MCP servers and override user settings.
- The `mcp_servers` example is a block to put in an existing `settings.json`, not a complete file: `settings.json` must also set `"schema_version": 1`, and a file without it fails every command at startup with `malformed settings file` (https://dev.meta.ai/docs/muse-code/configuration#settings-file).
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [MCP servers](../references/extending/mcp-servers.md)
- [MCP OAuth login](../references/extending/mcp-oauth-login.md)
