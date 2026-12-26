---
source: https://antigravity.google/docs/hooks
---

# Hooks

Run custom scripts or shell commands at specific points of Antigravity's execution loop to enforce rules, run linters, or capture diagnostics.

## Signature / Usage

```json
{
  "my-linter-hook": {
    "PostToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "./scripts/lint.sh",
            "timeout": 10
          }
        ]
      }
    ]
  },
  "safety-gate": {
    "enabled": false,
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "command": "./scripts/safety-check.sh"
          }
        ]
      }
    ]
  },
  "reminder": {
    "PreInvocation": [
      {
        "type": "command",
        "command": "./scripts/reminder.sh"
      }
    ]
  },
  "session-init": {
    "SessionStart": [
      {
        "type": "command",
        "command": "./scripts/init-env.sh"
      }
    ]
  }
}
```

```text
/hooks
```

## Options / Props

Hook definition fields (top-level keys of each named hook in `hooks.json`):

| Field | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | Optional. Set to `false` to disable the hook without removing it. Defaults to `true`. |
| `SessionStart` | array | Handlers that run once when a new conversation session starts, before the first model invocation. |
| `PreToolUse` | array | Handlers that run before a tool is executed. |
| `PostToolUse` | array | Handlers that run after a tool completes. |
| `PreInvocation` | array | Handlers that run before Antigravity calls the model. |
| `PostInvocation` | array | Handlers that run immediately after each model invocation completes. |
| `Stop` | array | Handlers that run when the execution loop terminates. |

Hook handler fields (each item in the `hooks` array):

| Field | Type | Description |
| --- | --- | --- |
| `type` | string | Optional. Currently only `"command"` is supported. Defaults to `"command"`. |
| `command` | string | Required. The shell command to execute. Antigravity runs it through `sh` on macOS and Linux and through `cmd.exe` on Windows. |
| `timeout` | integer | Optional. Timeout in seconds. Defaults to `30`. |

Supported events:

| Event | Description | Matcher Target |
| --- | --- | --- |
| `SessionStart` | Fires once when a new conversation session starts, before the first model invocation. | N/A (matcher ignored) |
| `PreToolUse` | Fires before a tool is executed. | Tool name (for example, `run_command`) |
| `PostToolUse` | Fires after a tool completes. | Tool name |
| `PreInvocation` | Fires before the model is called. | N/A (matcher ignored) |
| `PostInvocation` | Fires immediately after each model invocation completes. | N/A (matcher ignored) |
| `Stop` | Fires when execution terminates. | N/A (matcher ignored) |

Locations:

| Surface | Workspace level | Global level | Other |
| --- | --- | --- | --- |
| Antigravity App | `.agents/hooks.json` in your workspace root | `~/.gemini/config/hooks.json` | Plugin level: an installed plugin's `hooks.json` (managed from **Plugins** > **Installed**) |
| Antigravity CLI | `.agents/hooks.json` at your project root | `~/.gemini/config/hooks.json` (hooks in `~/.gemini/antigravity-cli/settings.json` aren't loaded) | Plugin level: an installed plugin's `hooks.json` |
| Antigravity IDE | `.agents/hooks.json` in your open project | `~/.gemini/config/hooks.json` | Manage from **…** > **Customizations** > **Hooks** in the agent side panel |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode), Antigravity IDE.
- Hooks intercept agent actions right before or immediately after execution (for example, running `prettier` after writing files). Inspect loaded hooks interactively in the CLI TUI with `/hooks`.
- `<app_data_dir>` in hook payloads resolves to `~/.gemini/antigravity` for the App, `~/.gemini/antigravity-cli` for the CLI, and `~/.gemini/antigravity-ide` for the IDE (settings.md says the IDE app data directory is `~/.gemini/antigravity-ide/`; mcp.md says the App and IDE share `~/.gemini/antigravity/` for MCP schema caching — both are kept as written in their pages).
- For `SessionStart`, `PreInvocation`, `PostInvocation`, and `Stop`, the structure is a flat list of handlers directly under the event key and the matcher is ignored.
- Failure behavior: user and workspace hooks fail open for every event, including `PreToolUse`. A missing binary, non-zero exit code, timeout, invalid JSON, or unrecognized `decision` is logged and ignored, so the tool call isn't blocked. A safety gate must exit `0` and print `{"decision": "deny", "reason": "..."}` even when it hits an internal error. Organization-required `PreToolUse` hooks stay fail-closed.
- Source contradiction (kept verbatim): the plugins page describes lifecycle hooks as "Synchronous shell commands or prompt evaluations" and lists `PreToolUse`, `PostToolUse`, `SessionStart`, and `Stop`; this page says only `"command"` handlers are supported and lists six events. Plugin-specific hook behavior is in plugin-component-agents-rules-hooks.md.
- Antigravity hooks use their own `hooks.json` schema and event names; they are distinct from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), OpenCode plugins (opencode-usage), and Gemini CLI hooks (google-gemini-cli).
- Source: https://antigravity.google/docs/hooks (retrieved 2026-12-26)

## Related

- [hook-matchers-and-tools.md](./hook-matchers-and-tools.md)
- [hook-input-output.md](./hook-input-output.md)
- [hook-invocation-and-stop-events.md](./hook-invocation-and-stop-events.md)
- [plugin-component-agents-rules-hooks.md](./plugin-component-agents-rules-hooks.md)
