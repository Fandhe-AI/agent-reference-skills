---
source: https://antigravity.google/docs/cli/reference#configuration-keys-settingsjson
---

# settings.json configuration keys

Every key you can set in `~/.gemini/antigravity-cli/settings.json`, with type and default. A key left out uses its default.

## Signature / Usage

This section lists every key you can set in `~/.gemini/antigravity-cli/settings.json`, with its type and default. A key you leave out uses its default. For how the CLI reads and saves the file, and for the keys that take an object, refer to CLI settings.

### Example `settings.json`

```json
{
    "agentMode": "auto",
    "colorScheme": "tokyo night",
    "altScreenMode": "always",
    "toolPermission": "proceed-in-sandbox",
    "notifications": true,
    "enableTerminalSandbox": true
}
```

## Options / Props

| Option Key Name | Value Type | System Default | Parameter Characteristics & Options |
| --- | --- | --- | --- |
| **`agentMode`** | string | `"auto"` where available (`v1.5.7+`), otherwise `""` (default mode) | Default startup execution mode: `""` (standard `default` mode), `"accept-edits"` (auto-approve workspace file edits), `"auto"` (`v1.3.5+` on macOS and Linux, `v1.4.4+` on Windows; requires the terminal sandbox; auto-approves workspace edits, allows reading files outside the workspace without prompting in `v1.5.14+`, automatically approves safe edits in other VCS repositories and non-replacing additions on safe non-hidden, non-system paths while other outside-workspace writes still prompt, runs commands in the terminal sandbox by default, and automatically checks any command that needs to run outside the sandbox so safe, reversible commands run without prompting while irreversible actions still prompt; not available for business or enterprise accounts; if it isn’t available, the CLI runs in `default` mode and `auto` is hidden from Shift + Tab and `/config`), or `"plan"` (research and outline steps before writing code). Can be overridden per session with `--mode`. |
| **`agentViewOnStart`** | boolean | `false` | Opens bare interactive sessions directly in Agent View on the next launch (`v1.6.0+`). Local sessions attach to or start the shared local CLI server unless `--no-server` is passed. Launches with `-c`, `-r`, `--conversation`, `--resume`, `-i`, or `--remote-control` stay in single-conversation view. |
| **`sharedServer`** | string | `"off"` | Controls default attachment to the shared local CLI server for local interactive sessions (`v1.6.0+`): `"off"` (stay standalone unless `--server`, `agy agentview`, or `agentViewOnStart` is used), `"attach"` (attach when a server is already running; otherwise stay standalone), or `"auto-start"` (attach to a running server, or start one in the background when inactive). Takes effect on the next launch. |
| **`colorScheme`** | string | `"terminal"` | Color theme: `"light"`, `"solarized light"`, `"colorblind-friendly light"`, `"dark"`, `"solarized dark"`, `"colorblind-friendly dark"`, `"tokyo night"`, `"terminal"` (inherits native shell colors), `"adaptive"` (`v1.5.23+`; switches between `lightColorScheme` and `darkColorScheme` when your terminal’s background changes between light and dark), or the name of a custom color theme in `~/.gemini/antigravity-cli/themes/` (`v1.6.1+`). |
| **`lightColorScheme`** | string | `"light"` | The scheme `"adaptive"` uses on a light terminal background (`v1.5.23+`): `"light"`, `"solarized light"`, `"colorblind-friendly light"`, `"terminal"`, or a custom light theme (`v1.6.1+`). Ignored by other color schemes. |
| **`darkColorScheme`** | string | `"dark"` | The scheme `"adaptive"` uses on a dark terminal background (`v1.5.23+`): `"dark"`, `"solarized dark"`, `"colorblind-friendly dark"`, `"tokyo night"`, `"terminal"`, or a custom dark theme (`v1.6.1+`). Ignored by other color schemes. |
| **`altScreenMode`** | string | `"default"` | Screen buffer usage: `"default"` (renders the conversation inline and opens full-screen views in the alternate screen), `"always"` (runs the whole TUI in the alternate screen), or `"never"` (never uses the alternate screen; available only in `settings.json`). |
| **`toolPermission`** | string | `"request-review"` | Global safety presets: `"request-review"` (prompts for write, bash, web, and MCP tools unless an allow rule covers them), `"proceed-in-sandbox"` (runs terminal commands without prompting when the sandbox is on and the command runs inside it; in `v1.4.4+`, behaves like `"request-review"` if the sandbox isn’t available), `"always-proceed"` (runs commands, web requests, and MCP tools without prompting unless an ask or deny rule matches), or `"strict"` (prompts before every tool action, including file reads, even if an allow rule matches). Deny rules apply in every mode. |
| **`artifactReviewPolicy`** | string | `"asks-for-review"` | Whether the agent waits for your review when it asks for feedback on an artifact, such as an implementation plan: `"asks-for-review"` (always waits), `"agent-decides"` (currently the same as `"asks-for-review"`), or `"always-proceed"` (never waits). Doesn’t affect file edits. |
| **`notifications`** | boolean | `false` | Rings the terminal bell and shows a desktop notification when the agent needs your approval or an answer, or finishes its turn. |
| **`showTips`** | boolean | `true` | Displays helpful usage tips while the agent is generating responses. |
| **`showFeedbackSurvey`** | boolean | `true` | Displays periodic quality feedback surveys upon active task completions. |
| **`editor`** | string | `"auto"` | External editor for opening artifacts and files and for composing prompts (Ctrl + G): `"auto"` (uses `$EDITOR`, then falls back to `vim`, or to `edit` and `notepad` on Windows), `"vim"`, `"emacs"`, or any other editor command. |
| **`editorMode`** | string | `"default"` | Prompt editing model: `"default"` (flat text editing) or `"vim"` (modal editing). Distinct from `editor`, which selects an external program. Refer to Vim editor mode. |
| **`vimInsertFirst`** | boolean | `false` | Starts Vim editing in Insert mode and makes a bare Enter submit. Requires `editorMode` set to `"vim"`. |
| **`allowNonWorkspaceAccess`** | boolean | `false` | Lets the agent read and edit files outside your workspace folders, subject to `toolPermission`, `agentMode`, and your permission rules (in `auto` mode in `v1.5.14+`, reading outside-workspace files is already allowed by default, and safe edits in other VCS repositories as well as non-replacing additions on safe non-hidden, non-system paths are automatically approved; other outside-workspace writes still ask unless this setting is `true` or a `write_file` allow rule matches). |
| **`enableTerminalSandbox`** | boolean | `false` | Restricts all local execution commands launched by agents to OS containment rings (in `v1.4.4+`, no effect if the sandbox isn’t available on your machine). |
| **`useG1Credits`** | boolean | `false` | Uses your AI credits for model requests after your plan’s quota runs out. Not available for business accounts. |
| **`verbosity`** | string | `"medium"` | Visual verbosity level: `"high"` (renders every tool call, command, and thought in full), `"medium"` (groups related tool calls and thoughts into summaries while keeping commands and responses visible), or `"low"` (renders only responses and collapses tool activity into a token usage summary). |
| **`runningLightSpeed`** | string | `"medium"` | Visual running light progress animation speed: `"fast"`, `"medium"`, `"slow"`, or `"off"`. |
| **`copyOnSelect`** | boolean | `true` | In alt-screen mode, copies text to the clipboard when you release a mouse selection. When `false`, the artifact viewer uses your terminal’s own text selection. |
| **`usageIndicators`** | string\[\] | `[]` | Opt-in live usage indicators around the prompt (**Usage Indicators** in `/config`; toggle with Space for a live preview): `"context"` (context window usage as a rounded percentage aligned with the auto-compaction ceiling, for example `ctx 42%`, on the bottom prompt divider), `"quota"` (active model’s remaining quota bar and percentage in the built-in status line), and `"reset"` (time until the active model’s quota resets in the built-in status line). |
| **`hideActiveItems`** | boolean | `false` | Hides the list of active subagents and background tasks below the prompt box (**Show Active Tasks** in `/config`). |
| **`pickerGrouping`** | string | `"none"` | How the `/resume` picker lists conversations: `"none"` (one list, most recent first) or `"grouped"` (grouped by workspace). |
| **`queuedMessages`** | string | `"queue"` | What happens to a message you send while the agent is working: `"queue"` (held until the current turn ends) or `"send-immediately"` (sent into the current turn; the agent reads it after its current step). |
| **`clearScrollbackOnResize`** | boolean | `true` | In inline rendering, clears your terminal’s scrollback when the CLI redraws the conversation, such as after you resize the window. |
| **`disableSlashCommands`** | boolean | `false` | In headless mode (`-p`), sends prompts that start with `/` as typed instead of running slash commands or skills. Same as `--disable-slash-commands`. |
| **`historySize`** | integer | `2000` | Prompt history entries kept on disk, trimmed when the CLI exits: `-1` keeps every entry, and `0` clears the history. |
| **`model`** | string | `""` | The model you chose with `/model`, saved by its label. |
| **`modelProvider`** | string | `""` | `"gemini"` sends model requests directly to the Gemini API with the key in `GEMINI_API_KEY` (Using a Gemini API key). |
| **`showThinking`** | boolean | `false` | Streams the model’s full thinking in the transcript while it thinks and keeps it expanded when done. Toggled with `/thinking [on\|off]`. |
| **`trustedWorkspaces`** | string\[\] | `[]` | Folders you chose to trust when the CLI asked. The CLI adds entries for you. |
| **`useTerminalCursor`** | boolean | `false` | Uses your terminal’s own cursor shape instead of a block cursor. |
| **`permissions`** | object | — | Allow, ask, and deny rules for the agent’s tools. Refer to `permissions`. |
| **`statusLine`** | object | — | Custom status line script. Refer to `statusLine` and `title`. |
| **`title`** | object | — | Custom terminal title script. Refer to `statusLine` and `title`. |
| **`sandboxProxy`** | object | — | HTTP proxy for sandboxed terminal commands. Refer to `sandboxProxy`. |
| **`customModelsConfig`** | object | — | Extra models for the Gemini API key setup. Refer to `customModelsConfig` and `gcp`. |
| **`gcp`** | object | — | Saved by the **Use a Google Cloud project** sign-in. Refer to `customModelsConfig` and `gcp`. |
| **`orchestrator`** | object | — | Model overrides (`planner` and `executor`) for Orchestrator mode. Refer to `orchestrator`. |
| **`voice`** | object | — | Persistent `/voice` preferences (`voiceMode`, `voice`, `fullDuplex`, `volume`, `playbackSpeed`). Also reads the legacy `live` key when `voice` is absent. Refer to `voice`. |

### Environment variables

The following environment variables override terminal rendering behavior for Antigravity CLI:

| Variable | Values | Description |
| --- | --- | --- |
| **`AGY_CLI_GRAPHICS`** | `kitty`, `iterm2`, `off`, `none`, `false`, `0` | Force an inline terminal graphics protocol or disable inline graphics (replaces `CLI_GRAPHICS`). Inside `tmux` 3.3+, set `AGY_CLI_GRAPHICS=kitty` with `set -g allow-passthrough on` to enable opt-in Kitty graphics passthrough. |
| **`AGY_CLI_OSC94`** | `on`, `off` | Override auto-detection for OSC 9;4 terminal progress bars. |

## Notes

- For autocomplete and validation in editors such as VS Code, add `"$schema": "https://antigravity.google/schemas/v1/settings.json"` at the top of the file (https://antigravity.google/docs/settings?tab=cli#editor-autocomplete-and-validation).
- **Enable Telemetry** in `/config` has no `settings.json` key: the CLI saves that choice with your account.
- How the CLI reads and saves the file, and the object-valued keys, are documented at https://antigravity.google/docs/settings?tab=cli.
- `modelProvider: "gemini"` with `GEMINI_API_KEY` sends requests to the Gemini API directly; the Gemini API itself is covered by google-gemini-api, and the separate Gemini CLI (`gemini`) by google-gemini-cli.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/reference (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.
- CLI 1.6.4 release notes add two settings that the reference page does not list yet: `terminalTitle` (`Terminal Title` in `/config`, `off` by default) shows agent status, session name and project in the terminal tab title, and `showHeadlessSessions` (`Show Headless Sessions`, `on` by default) controls whether headless runs appear in `/resume` and Agent View before you resume them interactively. Source: https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.4 (retrieved 2026-12-26).

## Related

- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [modes.md](./modes.md)
- [settings-and-tips.md](./settings-and-tips.md)
