---
source: https://docs.grok.com/build/features/permissions
---

# Permissions

Permissions decide which tool calls may run. The sandbox is separate: it limits what an approved call can do on the filesystem and network. This page covers the Terminal UI; the Agents Window has its own run-modes page.

## Signature / Usage

Default permission mode in user config only (`~/.grok/config.toml` or managed/requirements, not project `.grok/config.toml`):

```text
[ui]
permission_mode = "auto" # or "ask" | "always-approve"
```

Allow and deny rules:

```text
[permission]
rules = [
  { action = "allow", tool = "bash", pattern = "git *" },
  { action = "allow", tool = "read" },
  { action = "deny",  tool = "bash", pattern = "rm -rf *" },
]
```

## Options / Props

### Modes

| Mode | Behavior | Enter via |
| ---- | -------- | --------- |
| Ask (default when auto is unavailable) | Prompt for anything not already allowed | — |
| Auto (default in the Terminal UI) | Classifier auto-approves safe tools; dangerous ones may still prompt (`deny` rules and hooks still apply) | `/auto-review`, `Shift+Tab` when the feature is on |
| Always-approve | Auto-approve tool calls (`deny` rules and PreToolUse hooks still apply) | `/always-approve`, `Ctrl+O`, `Shift+Tab`, `grok --always-approve` |

## Notes

- `Shift+Tab` cycles Agent → Plan → Ask → Auto (when available) → Always-approve. Ask in that cycle is ask mode, not the Ask permission mode in the table. `/auto-review` only appears when the auto permission-mode feature is enabled. Running `/auto-review` while always-approve is on (or the reverse) switches modes rather than stacking them. Status shows `auto-review` while auto is active, next to `plan` or `ask` when one of those is on.
- Legacy keys `approval_mode` and `yolo = true` still work; `permission_mode` wins when more than one is set.
- Plan mode is independent: edit tools stay limited while planning, and the plan review UI is not skipped under auto or always-approve.
- Headless modes such as `dontAsk` and locking always-approve off are covered in the Enterprise Deployments docs (https://docs.grok.com/build/enterprise#permissions).
- `--allow` / `--deny` take the same patterns per invocation. Supported filters include `Bash`, `Edit`, `Read`, `Grep`, `MCPTool`, `WebFetch`, and `WebSearch`. `deny` always wins over `allow`.
- A remembered "always allow" grant still prompts for dangerous patterns such as `rm` and `git push`. An explicit config or CLI allow rule auto-approves them. Under always-approve they run unless you add a deny.
- Grok Build permissions are a separate product feature from Claude Code permissions (anthropic-claude-code-admin skill), OpenAI Codex approvals (openai-codex skill), and OpenCode permissions (opencode-usage skill); rule syntax and config files differ.
- Source: https://docs.grok.com/build/features/permissions (retrieved 2026-12-07)

## Related

- [Sandbox](./sandbox.md)
- [Plan mode](./plan-mode.md)
- [Hooks](./hooks.md)
