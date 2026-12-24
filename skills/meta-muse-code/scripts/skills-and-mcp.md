---
source: https://dev.meta.ai/docs/muse-code/extending
---

# Skills and MCP

Manage Muse Code skills and MCP servers from the command line.

## Signature / Usage

### Manage skills

```bash
muse skills list                    # every skill, all sources
muse skills inspect <skill-id>
muse skills enable <skill-id> --scope project
muse skills install ./my-skill --scope user
muse skills validate ./my-skill     # check it before installing
muse skills import --from claude    # or: --from codex
```

Invoke built-in skills in a session with `/plan`, `/grill`, `/taste`, `/threejs` and `/migrate`.

### Declare an MCP server in settings

```json
{ "mcp_servers": {
    "my-tools": { "transport": "stdio", "command": "my-mcp-server", "args": [] }
} }
```

### Sign in to a remote MCP server

```bash
muse mcp login <server>
muse mcp logout <server>
```

### Inspect, add and remove MCP servers

`muse mcp list`

`muse mcp get`

`muse mcp add`

`muse mcp add-json`

`muse mcp remove`

### See connected servers in a session

`/mcp`

## Notes

- `muse mcp list` and `muse mcp get` show source, transport and sign-in status; `muse mcp add` and `add-json` save servers to user settings or the project file, and `muse mcp remove` deletes them from there. Their arguments are not given in the fetched docs (changelog entries only).
- MCP tools are not sandboxed; connect only servers you trust. Approval still applies.
- `muse skills import` brings skills from Claude Code or Codex; `/migrate` imports memory notes and MCP servers.
- Muse Code skills and MCP configuration are separate from Claude Code, OpenAI Codex and OpenCode, although `~/.claude/skills` and `$CODEX_HOME/skills` are also discovered.
- The `mcp_servers` example is a block to put in an existing `settings.json`, not a complete file: `settings.json` must also set `"schema_version": 1`, and a file without it fails every command at startup with `malformed settings file` (https://dev.meta.ai/docs/muse-code/configuration#settings-file).
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [config.md](./config.md)
- [../references/extending/mcp-servers.md](../references/extending/mcp-servers.md)
- [../references/extending/skills.md](../references/extending/skills.md)
