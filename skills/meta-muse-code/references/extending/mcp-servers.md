---
source: https://dev.meta.ai/docs/muse-code/extending
---

# MCP servers

Connect external tools through the Model Context Protocol (MCP). Declare servers in the `mcp_servers` block of your [settings file](https://dev.meta.ai/docs/muse-code/configuration#settings-file).

## Signature / Usage

```json
{ "mcp_servers": {
    "my-tools": { "transport": "stdio", "command": "my-mcp-server", "args": [] }
} }
```

## Options / Props

| Key | Applies to | Description |
| --- | --- | --- |
| `transport` | all | Either `stdio` or `streamable_http`. |
| `command`, `args`, `env` | `stdio` | Process to launch and its arguments and environment. |
| `framing` | `stdio` | Optional; controls message framing. A non-default `framing` value on `streamable_http` fails validation. |
| `url`, `headers` | `streamable_http` | Remote endpoint and headers. |
| `enabled` | all | Every server takes `enabled`. |
| `mode` | all | Defaults to `required`; set to `optional` to skip the server with a warning when it is unavailable. |

## Notes

- If a `required` server fails to start, the whole run aborts.
- Server configs support `${VAR}` environment-variable interpolation, and Muse Code passes `MUSE_SESSION_ID` to `stdio` servers.
- A tool whose server declares it read-only runs without an approval prompt under [on-request approvals](https://dev.meta.ai/docs/muse-code/permissions#approval-modes). Run `/mcp` in an interactive session to see a live inventory of connected servers and their tools.
- A named toolset (`run.toolset`) can select MCP tools by full name, such as `mcp__docs__search`, or with a trailing `*`: `mcp__docs__*` selects every tool from the `docs` server, and `mcp__docs__search*` selects its tools whose names start with `search`. If a selected MCP tool is still missing after the MCP servers start, the run stops before contacting the model and lists every missing name.
- Warning: MCP tools are not sandboxed. Only connect servers you trust. An MCP server runs as an ordinary child process (stdio) or a direct network connection, outside the filesystem and network [sandbox](https://dev.meta.ai/docs/muse-code/permissions#sandbox). Approval still applies, but containment does not.
- The source page describes only the settings file. The changelog adds that trusted project `.mcp.json` files also load MCP servers and override user settings (1.4.0), and that sessions in untrusted workspaces start no MCP servers (1.4.15).
- This is MCP as configured in Muse Code (consumer side); it is separate from MCP in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex) and OpenCode (opencode-usage), and from the protocol specification (mcp-spec).
- The `mcp_servers` example is a block to put in an existing `settings.json`, not a complete file: `settings.json` must also set `"schema_version": 1`, and a file without it fails every command at startup with `malformed settings file` (https://dev.meta.ai/docs/muse-code/configuration#settings-file).
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [mcp-oauth-login.md](./mcp-oauth-login.md)
- [hooks.md](./hooks.md)
- [skills.md](./skills.md)
