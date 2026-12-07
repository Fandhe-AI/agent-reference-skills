---
source: https://geminicli.com/docs/reference/configuration
---

# general

Settings under the top-level `general` category of `settings.json`: editor, approval mode, updates, notifications, checkpointing, Plan Mode, retries and session retention.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "general": {
    "vimMode": true,
    "preferredEditor": "code",
    "sessionRetention": {
      "enabled": true,
      "maxAge": "30d",
      "maxCount": 100
    }
  },
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `general.preferredEditor` | enum | `undefined` | The preferred editor to open files in. Must be one of the built-in supported identifiers. Use /editor in the CLI to pick interactively, or leave unset to use $VISUAL/$EDITOR. Values: `"vscode"`, `"vscodium"`, `"windsurf"`, `"cursor"`, `"zed"`, `"antigravity"`, `"sublimetext"`, `"lapce"`, `"nova"`, `"bbedit"`, `"vim"`, `"neovim"`, `"emacs"`, `"hx"`, `"emacsclient"`, `"micro"` |
| `general.openEditorInNewWindow` | boolean | `false` | Open VS Code-family editors in a new window when editing files. |
| `general.vimMode` | boolean | `false` | Enable Vim keybindings |
| `general.defaultApprovalMode` | enum | `"default"` | The default approval mode for tool execution. 'default' prompts for approval, 'auto_edit' auto-approves edit tools, and 'plan' is read-only mode. YOLO mode (auto-approve all actions) can only be enabled via command line (--yolo or --approval-mode=yolo). Values: `"default"`, `"auto_edit"`, `"plan"` |
| `general.devtools` | boolean | `false` | Enable DevTools inspector on launch. |
| `general.enableAutoUpdate` | boolean | `true` | Enable automatic updates. |
| `general.enableAutoUpdateNotification` | boolean | `true` | Enable update notification prompts. |
| `general.enableNotifications` | boolean | `false` | Enable terminal run-event notifications for action-required prompts and session completion. |
| `general.notificationMethod` | enum | `"auto"` | How to send terminal notifications. Values: `"auto"`, `"osc9"`, `"osc777"`, `"bell"` |
| `general.checkpointing.enabled` | boolean | `false` | Enable session checkpointing for recovery. Requires restart: Yes |
| `general.plan.enabled` | boolean | `true` | Enable Plan Mode for read-only safety during planning. Requires restart: Yes |
| `general.plan.directory` | string | `undefined` | The directory where planning artifacts are stored. If not specified, defaults to the system temporary directory. A custom directory requires a policy to allow write access in Plan Mode. Requires restart: Yes |
| `general.plan.modelRouting` | boolean | `true` | Automatically switch between Pro and Flash models based on Plan Mode status. Uses Pro for the planning phase and Flash for the implementation phase. |
| `general.retryFetchErrors` | boolean | `true` | Retry on "exception TypeError: fetch failed sending request" errors. |
| `general.maxAttempts` | number | `10` | Maximum number of attempts for requests to the main chat model. Cannot exceed 10. |
| `general.debugKeystrokeLogging` | boolean | `false` | Enable debug logging of keystrokes to the console. |
| `general.sessionRetention.enabled` | boolean | `true` | Enable automatic session cleanup |
| `general.sessionRetention.maxAge` | string | `"30d"` | Automatically delete chats older than this time period (e.g., "30d", "7d", "24h", "1w") |
| `general.sessionRetention.maxCount` | number | `undefined` | Alternative: Maximum number of sessions to keep (most recent) |
| `general.sessionRetention.minRetention` | string | `"1d"` | Minimum retention period (safety limit, defaults to "1d") |
| `general.topicUpdateNarration` | boolean | `true` | Enable the Topic & Update communication model for reduced chattiness and structured progress reporting. |
| `general.logRagSnippets` | boolean | `false` | Log full Code Customization (RAG) retrieved snippets to a local file for debugging. |

## Notes

- Gemini CLI's approval modes and Plan Mode are separate from Claude Code permission modes (anthropic-claude-code-admin skill), OpenAI Codex approvals (openai-codex skill) and OpenCode permissions (opencode-usage skill).
- Source inconsistency: the Example `settings.json` sets `"preferredEditor": "code"`, but the settings table lists the allowed values of `general.preferredEditor` as `"vscode"`, `"vscodium"`, `"windsurf"`, `"cursor"`, `"zed"`, `"antigravity"`, `"sublimetext"`, `"lapce"`, `"nova"`, `"bbedit"`, `"vim"`, `"neovim"`, `"emacs"`, `"hx"`, `"emacsclient"` and `"micro"`. The example is reproduced as written in the source.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [command-line-arguments](./command-line-arguments.md)
- [ui](https://geminicli.com/docs/reference/configuration)
