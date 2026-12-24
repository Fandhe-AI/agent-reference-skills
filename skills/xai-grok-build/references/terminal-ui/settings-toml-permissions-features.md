---
source: https://docs.grok.com/build/settings/reference#toml-values
---

# config.toml: permissions, features, skills and plugins

`[permission]`, `[features]`, `[subagents]`, `[memory]`, `[goal]`, `[skills]`, `[plugins]` and `[compat.*]` keys.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/enterprise

```bash
grok -p "Review the API changes" \
  --permission-mode dontAsk \
  --allow 'Bash(git *)' \
  --allow 'Bash(gh *)' \
  --allow 'Read' \
  --allow 'Grep' \
  --deny 'Bash(rm -rf *)' \
  --sandbox strict
```

## Options / Props

### `[permission]`

Project-scoped and user-scoped. Evaluation order: **deny > ask > allow**.

| Setting | Values | Description |
| --- | --- | --- |
| `allow` / `deny` / `ask` | rule string arrays | Compact rules, for example `Bash(git *)`, `Read(src/**)`, `Edit(**/*.rs)`, `MCPTool(server__*)`. |
| `rules` | array of `{ action, tool, pattern? }` | Verbose form. `action`: `allow` \| `deny` \| `ask`. `tool`: `any` \| `bash` \| `edit` \| `read` \| `grep` \| `mcp` \| `webfetch`. |

### `[features]`, `[subagents]`, and `[memory]`

| Setting | Section | Values / default | Description |
| --- | --- | --- | --- |
| `web_fetch` | `[features]` | `true` / `false` | Enable the `web_fetch` tool. |
| `lsp_tools` | `[features]` | `true` / `false` (default off) | Expose the LSP tool. |
| `write_file` | `[features]` | `true` / `false` (default on) | Enable the `write` tool. |
| `keybindings` | `[features]` | `true` / `false` | Read custom keys from `~/.grok/keybindings.toml`. From Grok Build 2.0.15, Grok's remote settings turn this on; on an earlier build, or without them, it is off. |
| `enabled` | `[subagents]` | `true` / `false` (default on) | Subagent / task tool master switch. |
| `toggle` | `[subagents.toggle]` | map of subagent → bool | Enable or disable individual subagent types. |
| `models` | `[subagents.models]` | map of subagent → model id | Per-subagent model routing. |
| `enabled` | `[memory]` | `true` / `false` (default on) | Cross-session memory switch. |
| `enabled` | `[goal]` | `true` / `false` (default on) | Enable `/goal`. |

### `[skills]`, `[plugins]`, and `[compat.*]`

| Setting | Section | Values | Description |
| --- | --- | --- | --- |
| `paths` | `[skills]` / `[plugins]` | path lists | Extra skill or plugin directories. |
| `disabled` | `[skills]` / `[plugins]` | name lists | Discover but do not activate. |
| `enabled` | `[plugins]` | name lists | Explicitly enable plugins (project plugins may default off). |
| `skills` / `rules` / `agents` / `mcps` / `hooks` | `[compat.cursor]` / `[compat.claude]` | `true` / `false` (default `true`) | Scan `.cursor/` or Claude harness directories. |

## Notes

- The Signature example is the headless permission example from the Enterprise page; the `[permission]` rule syntax above is the config counterpart of `--allow` / `--deny`.
- Grok Build's permission rules, skills, plugins and subagents are its own; they are distinct from Claude Code's permissions and Agent Skills (SKILL.md), OpenAI Codex rules and OpenCode skills (see anthropic-claude-code-admin, anthropic-claude-code-extend, openai-codex, opencode-usage).
- Source: https://docs.grok.com/build/settings/reference (retrieved 2026-12-24)

## Related

- [Session modes](./modes.md)
- [Enterprise security controls](./enterprise-security-controls.md)
- [Tools and sandbox TOML](./settings-toml-tools-sandbox.md)
