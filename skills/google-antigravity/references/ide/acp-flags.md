---
source: https://antigravity.google/docs/ide/extensions/acp#flags
---

# agy acp flags

Flags for the `agy acp` server. Add flags after `acp` in the client's `args` list.

## Signature / Usage

For example, `["acp", "--sandbox"]`. Snippet taken from https://antigravity.google/docs/ide/extensions/acp (append flags after `acp` in `args`):

```json
{
  "acp.agents": {
    "Antigravity": {
      "command": "agy",
      "args": ["acp"]
    }
  }
}
```

## Options / Props

| Flag | Default | Description |
| --- | --- | --- |
| `--add-dir` | — | Add a directory to the workspace. Repeat for more directories. |
| `--agent` | — | Agent to use for ACP sessions (refer to `agy agents`) |
| `--sandbox` | `false` | Run with terminal sandbox restrictions enabled |
| `--dangerously-skip-permissions` | `false` | Auto-approve all tool permission requests |
| `--process-per-session` | `false` | Serve each session from an isolated worker process (used by default for ACP Registry installs) |
| `--ide-mcp-port` | — | Port of the editor's MCP server to expose its tools to the agent. Requires `nc` on `PATH`. |
| `--login` | `false` | Sign in with a personal Google Account interactively in the terminal by pasting a code, then exit. Works over SSH. |
| `--log-file` | — | Write the ACP server log to this path |
| `--disable-telemetry` | `false` | Disable telemetry for this server |

## Notes

- Use `--dangerously-skip-permissions` only in a sandboxed or disposable environment.
- These flags belong to Antigravity CLI's `agy`; they are unrelated to Claude Code, OpenAI Codex, or OpenCode flags of similar names (anthropic-claude-code, openai-codex, opencode-usage skills).
- Next steps listed in the source: Permissions (https://antigravity.google/docs/permissions), MCP (https://antigravity.google/docs/mcp), Headless mode (https://antigravity.google/docs/cli/headless), and the CLI Reference (https://antigravity.google/docs/cli/reference).
- Source: https://antigravity.google/docs/ide/extensions/acp (retrieved 2026-12-23)

## Related

- [acp](./acp.md)
- [acp-authentication](./acp-authentication.md)
