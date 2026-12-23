---
source: https://antigravity.google/docs/settings
---

# Antigravity CLI configuration options

Reference for the options in the `/config` panel and `settings.json`: safety and permissions, display, editor and notifications, conversations, AI credits, and `settings.json`-only keys.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/settings (the `settings.json` example in the CLI settings section):

```json
{
  "$schema": "https://antigravity.google/schemas/v1/settings.json",
  "agentMode": "accept-edits",
  "colorScheme": "tokyo night",
  "notifications": true
}
```

## Options / Props

Safety and permissions:

| Option (`settings.json` key) | Values | Description |
| --- | --- | --- |
| Agent Mode (`agentMode`) | `auto`, `default` (or `""`), `accept-edits`, `plan` | Session execution mode for file edits, command evaluation, and planning (also `--mode` per session or Shift + Tab). `auto` (default since `v1.5.7` where available): approves workspace edits, allows reading outside the workspace without prompting in `v1.5.14+`, approves safe edits in other VCS repositories and non-replacing additions on safe, non-hidden, non-system paths (other outside-workspace writes still ask), runs commands in the terminal sandbox, and auto-evaluates commands that need to run outside it. `default`: prompts for interactive diff review before modifying or creating files and follows `toolPermission` for commands. `accept-edits`: approves workspace edits and creations while following `toolPermission` for commands. `plan`: prepends `/plan` so the agent analyzes the codebase and outlines a plan before making edits. |
| Tool Permission (`toolPermission`) | `request-review` (default), `proceed-in-sandbox`, `strict`, `always-proceed` | When the agent asks for approval outside `auto` mode. `request-review`: prompts before write, bash, web, or MCP tools unless an allow rule covers the action. `proceed-in-sandbox`: runs commands without prompting when Sandbox Mode is on and the command runs inside the sandbox; otherwise prompts. `strict`: prompts before every tool action, including file reads, even when an allow rule matches (overrides `auto`). `always-proceed`: runs commands, web requests, and MCP tools without prompting except actions matching an ask or deny rule (highest risk; overrides `auto`). Deny rules block an action in every mode. |
| Artifact Review (`artifactReviewPolicy`) | `asks-for-review` (default), `agent-decides`, `always-proceed` | Whether the agent stops for your review when it asks for feedback on an artifact such as an implementation plan. `agent-decides` currently works the same as `asks-for-review`. Doesn't affect file edits. |
| Sandbox Mode (`enableTerminalSandbox`) | on / off | Restricts all agent-initiated terminal commands to a secure OS container. `auto` mode enables it automatically. |
| Non-Workspace Access (`allowNonWorkspaceAccess`) | on / off (default off) | Lets the agent read and edit files outside your workspace folders, subject to Tool Permission, Agent Mode, and permission rules. |

Display and rendering:

| Option (`settings.json` key) | Values | Description |
| --- | --- | --- |
| Rendering Mode (`altScreenMode`) | `default`, `always`, `never` (`settings.json` only) | How the TUI uses your terminal (see settings-cli.md). |
| Color Scheme (`colorScheme`) | `terminal` (default), `light`, `solarized light`, `colorblind-friendly light`, `dark`, `solarized dark`, `colorblind-friendly dark`, `tokyo night`, `adaptive` (`v1.5.23+`), or a custom theme stored in `~/.gemini/antigravity-cli/themes/` | Run `/theme` to import or create custom themes (see [themes-cli.md](./themes-cli.md)). With `adaptive`, the CLI switches between a light scheme (`lightColorScheme`, default `light`) and a dark scheme (`darkColorScheme`, default `dark`) when your terminal's background changes; until the terminal reports its background, `adaptive` uses `terminal`. |
| Animation Speed (`runningLightSpeed`) | `fast`, `medium` (default), `slow`, `off` | Speed of the progress indicator animation. |
| Verbosity (`verbosity`) | `high`, `medium` (default), `low` | `high` shows every tool call, command, and thought in full; `medium` groups related calls and thoughts into short summaries; `low` shows only responses and collapses tool activity into a token usage summary. |
| Show Active Tasks (`hideActiveItems`) | on (default) / off | Shows active subagents and background tasks below the prompt box; turning it off saves `"hideActiveItems": true`. |
| Copy on Select (`copyOnSelect`) | on (default) / off | In alt-screen mode, copies text to the clipboard when you release a mouse selection; when off, the artifact viewer uses your terminal's own text selection. |
| Usage Indicators (`usageIndicators`) | array of `context`, `quota`, `reset` (default `[]`) | Opt-in live usage readouts around the prompt: context window usage, remaining model quota, and time until the quota resets. `quota` and `reset` are omitted when a custom `statusLine` command replaces the built-in status line, unless `stack_with_default` is `true`. |

Editor and notifications:

| Option (`settings.json` key) | Values | Description |
| --- | --- | --- |
| Editor (`editor`) | `auto` (default), `vim`, `emacs`, or **other…** | External editor for artifacts and files and for composing prompts (Ctrl + G). `auto` uses `$EDITOR`, falling back to `vim` on macOS and Linux or `edit` then `notepad` on Windows. |
| Editor Mode (`editorMode`) | `default`, `vim` | Editing model inside the CLI prompt (independent of `editor`). |
| Editor Mode › Insert First (`vimInsertFirst`) | on / off (default off) | Appears when Editor Mode is `vim`; the prompt starts in Insert mode and a bare Enter submits. |
| Notifications (`notifications`) | on / off (default off) | Rings the terminal bell and shows a desktop notification when the agent needs approval or an answer, or finishes its turn. |

Conversations, credits, and feedback:

| Option (`settings.json` key) | Values | Description |
| --- | --- | --- |
| Queued Messages (`queuedMessages`) | `queue` (default), `send-immediately` | What happens to a message sent while the agent is working: held until the turn ends, or sent into the current turn. Alt + M sends one message the other way. |
| Conversation Picker Grouping (`pickerGrouping`) | `none` (default), `grouped` | How the `/resume` picker lists conversations; Ctrl + F in the picker switches views for that session only. |
| Agent View on Start (`agentViewOnStart`) | on / off (default off) | Opens bare interactive sessions directly in Agent View (`v1.6.0+`); takes effect on the next launch. |
| Shared Server (`sharedServer`) | `off` (default), `attach`, `auto-start` | Whether local interactive sessions attach to or start the shared local CLI server (`v1.6.0+`); takes effect on the next launch. Agent View attaches to or starts one regardless, unless you pass `--no-server`. |
| Use AI Credits (`useG1Credits`) | on / off (default off) | Allows the CLI to use your AI credits for model requests after your plan's quota runs out. Not shown for business accounts. |
| Enable Telemetry | on / off | Collects usage data to help Google improve Antigravity. Saved with your account instead of `settings.json`; always off for business accounts. |
| Show Tips (`showTips`) | on (default) / off | Shows usage tips while the agent is generating responses. |
| Show Feedback Survey (`showFeedbackSurvey`) | on (default) / off | Enables periodic brief surveys after task completions. |

Settings available only in `settings.json` (no `/config` option):

| Key | Type / default | Description |
| --- | --- | --- |
| `clearScrollbackOnResize` | boolean, default `true` | In inline rendering, clears your terminal's scrollback when the CLI redraws the conversation, such as after you resize the window. Set to `false` to keep earlier terminal output. |
| `disableSlashCommands` | boolean, default `false` | In headless mode (`-p`), sends prompts that start with `/` to the model as typed instead of running them as slash commands or skills. Same as the `--disable-slash-commands` flag. |
| `historySize` | integer, default `2000` | Number of prompt history entries kept on disk. The CLI trims the history when it exits: `-1` keeps every entry, and `0` clears the history. |
| `model` | string, default `""` | The model you chose with `/model`, saved by its label. If that model is no longer available, the CLI uses the default model and shows a warning. |
| `modelProvider` | string, default `""` | Set to `"gemini"` to send model requests directly to the Gemini API with the key in `GEMINI_API_KEY`. |
| `showThinking` | boolean, default `false` | Streams the model's full thinking in the transcript and keeps it expanded when done. Toggled with `/thinking [on\|off]`. |
| `trustedWorkspaces` | string\[\], default `[]` | Folders you chose to trust when the CLI asked. The CLI adds entries for you. |
| `useTerminalCursor` | boolean, default `false` | Uses your terminal's own cursor shape instead of a block cursor. |

## Notes

- Available on: Antigravity CLI. Each option lists its `settings.json` key in parentheses; for one table of every key with its type and default, see the CLI reference (cli/reference-settings.md).
- `auto` mode is available in `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows for individual accounts, and in `v1.5.6+` for Google Cloud project pay-as-you-go; it isn't available on organization-managed Google Workspace or Gemini Enterprise accounts yet. If `agentMode` is set to `auto` where `auto` isn't available, the CLI starts in `default` mode. Starting in `v1.4.4`, if the sandbox isn't available, Sandbox Mode has no effect, `/config` hides it along with `proceed-in-sandbox` and `auto`, and a saved `proceed-in-sandbox` behaves like `request-review`.
- In `auto` mode in `v1.5.14+`, reading outside-workspace files is already allowed by default, and safe edits in other VCS repositories as well as non-replacing additions on safe, non-hidden, non-system paths are automatically approved; other outside-workspace writes still ask unless `allowNonWorkspaceAccess` is enabled or a `write_file` allow rule matches.
- Vim modal editing is described in the CLI references (cli vim editor mode); `modelProvider` and the Gemini API key are described on the install page (install.md).
- Source: https://antigravity.google/docs/settings (retrieved 2026-12-23)

## Related

- [settings-cli.md](./settings-cli.md)
- [settings-cli-object-settings.md](./settings-cli-object-settings.md)
- [permissions-cli.md](./permissions-cli.md)
- [../cli/reference-settings.md](../cli/reference-settings.md)
- [../cli/modes.md](../cli/modes.md)
