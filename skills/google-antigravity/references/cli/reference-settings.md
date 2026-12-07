---
source: https://antigravity.google/docs/cli/reference#configuration-keys-settingsjson
---

# settings.json configuration keys

Every key you can set in `~/.gemini/antigravity-cli/settings.json`, with type and default. A key left out uses its default.

## Signature / Usage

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
| **`agentMode`** | string | `"auto"` where available (`v1.5.7+`), otherwise `""` (default mode) | Default startup [execution mode](https://antigravity.google/docs/cli/modes): `""` (standard `default` mode), `"accept-edits"` (auto-approve workspace file edits), `"auto"` (`v1.3.5+` on macOS and Linux, `v1.4.4+` on Windows; requires the terminal sandbox; auto-approves workspace edits, allows reading files outside the workspace without prompting in `v1.5.14+` while outside-workspace writes still prompt, runs commands in the terminal sandbox by default, and automatically checks any command that needs to run outside the sandbox so safe, reversible commands run without prompting while irreversible actions still prompt; not available for business or enterprise accounts; if it isn’t available, the CLI runs in `default` mode and `auto` is hidden from Shift + Tab and `/config`), or `"plan"` (research and outline steps before writing code). Can be overridden per session with `--mode`. |
| **`colorScheme`** | string | `"terminal"` | Color theme: `"light"`, `"solarized light"`, `"colorblind-friendly light"`, `"dark"`, `"solarized dark"`, `"colorblind-friendly dark"`, `"tokyo night"`, `"terminal"` (inherits native shell colors), or `"adaptive"` (`v1.5.23+`; switches between `lightColorScheme` and `darkColorScheme` when your terminal’s background changes between light and dark). |
| **`lightColorScheme`** | string | `"light"` | The scheme `"adaptive"` uses on a light terminal background: `"light"`, `"solarized light"`, `"colorblind-friendly light"`, or `"terminal"` (`v1.5.23+`). Ignored by other color schemes. |
| **`darkColorScheme`** | string | `"dark"` | The scheme `"adaptive"` uses on a dark terminal background: `"dark"`, `"solarized dark"`, `"colorblind-friendly dark"`, `"tokyo night"`, or `"terminal"` (`v1.5.23+`). Ignored by other color schemes. |
| **`altScreenMode`** | string | `"default"` | Screen buffer usage: `"default"` (renders the conversation inline and opens full-screen views in the alternate screen), `"always"` (runs the whole TUI in the alternate screen), or `"never"` (never uses the alternate screen; available only in `settings.json`). |
| **`toolPermission`** | string | `"request-review"` | Global safety presets: `"request-review"` (prompts for write, bash, web, and MCP tools unless an allow rule covers them), `"proceed-in-sandbox"` (runs terminal commands without prompting when the sandbox is on and the command runs inside it; in `v1.4.4+`, behaves like `"request-review"` if the sandbox isn’t available), `"always-proceed"` (runs commands, web requests, and MCP tools without prompting unless an ask or deny rule matches), or `"strict"` (prompts before every tool action, including file reads, even if an allow rule matches). Deny rules apply in every mode. |
| **`artifactReviewPolicy`** | string | `"asks-for-review"` | Whether the agent waits for your review when it asks for feedback on an artifact, such as an implementation plan: `"asks-for-review"` (always waits), `"agent-decides"` (currently the same as `"asks-for-review"`), or `"always-proceed"` (never waits). Doesn’t affect file edits. |
| **`notifications`** | boolean | `false` | Rings the terminal bell and shows a desktop notification when the agent needs your approval or an answer, or finishes its turn. |
| **`showTips`** | boolean | `true` | Displays helpful usage tips while the agent is generating responses. |
| **`showFeedbackSurvey`** | boolean | `true` | Displays periodic quality feedback surveys upon active task completions. |
| **`editor`** | string | `"auto"` | External editor for opening artifacts and files and for composing prompts (Ctrl + G): `"auto"` (uses `$EDITOR`, then falls back to `vim`, or to `edit` and `notepad` on Windows), `"vim"`, `"emacs"`, or any other editor command. |
| **`editorMode`** | string | `"default"` | Prompt editing model: `"default"` (flat text editing) or `"vim"` (modal editing). Distinct from `editor`, which selects an external program. Refer to [Vim editor mode](https://antigravity.google/docs/cli/vim-editor-mode). |
| **`vimInsertFirst`** | boolean | `false` | Starts Vim editing in Insert mode and makes a bare Enter submit. Requires `editorMode` set to `"vim"`. |
| **`allowNonWorkspaceAccess`** | boolean | `false` | Lets the agent read and edit files outside your workspace folders, subject to `toolPermission`, `agentMode`, and your permission rules (in `auto` mode in `v1.5.14+`, reading outside-workspace files is already allowed by default, while creating or editing them still asks unless this setting is `true` or a `write_file` allow rule matches). |
| **`enableTerminalSandbox`** | boolean | `false` | Restricts all local execution commands launched by agents to OS containment rings (in `v1.4.4+`, no effect if the sandbox isn’t available on your machine). |
| **`useG1Credits`** | boolean | `false` | Uses your AI credits for model requests after your plan’s quota runs out. Not available for business accounts. |
| **`verbosity`** | string | `"medium"` | Visual verbosity level: `"high"` (renders every tool call, command, and thought in full), `"medium"` (groups related tool calls and thoughts into summaries while keeping commands and responses visible), or `"low"` (renders only responses and collapses tool activity into a token usage summary). |
| **`runningLightSpeed`** | string | `"medium"` | Visual running light progress animation speed: `"fast"`, `"medium"`, `"slow"`, or `"off"`. |
| **`copyOnSelect`** | boolean | `true` | In alt-screen mode, copies text to the clipboard when you release a mouse selection. When `false`, the artifact viewer uses your terminal’s own text selection. |
| **`hideActiveItems`** | boolean | `false` | Hides the list of active subagents and background tasks below the prompt box (**Show Active Tasks** in `/config`). |
| **`pickerGrouping`** | string | `"none"` | How the [`/resume`](https://antigravity.google/docs/cli/commands/resume) picker lists conversations: `"none"` (one list, most recent first) or `"grouped"` (grouped by workspace). |
| **`queuedMessages`** | string | `"queue"` | What happens to a message you send while the agent is working: `"queue"` (held until the current turn ends) or `"send-immediately"` (sent into the current turn; the agent reads it after its current step). |
| **`clearScrollbackOnResize`** | boolean | `true` | In inline rendering, clears your terminal’s scrollback when the CLI redraws the conversation, such as after you resize the window. |
| **`disableSlashCommands`** | boolean | `false` | In [headless mode](https://antigravity.google/docs/cli/headless) (`-p`), sends prompts that start with `/` as typed instead of running slash commands or skills. Same as `--disable-slash-commands`. |
| **`historySize`** | integer | `2000` | Prompt history entries kept on disk, trimmed when the CLI exits: `-1` keeps every entry, and `0` clears the history. |
| **`model`** | string | `""` | The model you chose with `/model`, saved by its label. |
| **`modelProvider`** | string | `""` | `"gemini"` sends model requests directly to the Gemini API with the key in `GEMINI_API_KEY` ([Using a Gemini API key](https://antigravity.google/docs/install#using-a-gemini-api-key)). |
| **`trustedWorkspaces`** | string\[\] | `[]` | Folders you chose to trust when the CLI asked. The CLI adds entries for you. |
| **`useTerminalCursor`** | boolean | `false` | Uses your terminal’s own cursor shape instead of a block cursor. |
| **`permissions`** | object | — | Allow, ask, and deny rules for the agent’s tools. Refer to [`permissions`](https://antigravity.google/docs/settings?tab=cli#permissions). |
| **`statusLine`** | object | — | Custom status line script. Refer to [`statusLine` and `title`](https://antigravity.google/docs/settings?tab=cli#statusline-and-title). |
| **`title`** | object | — | Custom terminal title script. Refer to [`statusLine` and `title`](https://antigravity.google/docs/settings?tab=cli#statusline-and-title). |
| **`sandboxProxy`** | object | — | HTTP proxy for sandboxed terminal commands. Refer to [`sandboxProxy`](https://antigravity.google/docs/settings?tab=cli#sandboxproxy). |
| **`customModelsConfig`** | object | — | Extra models for the Gemini API key setup. Refer to [`customModelsConfig` and `gcp`](https://antigravity.google/docs/settings?tab=cli#custommodelsconfig-and-gcp). |
| **`gcp`** | object | — | Saved by the **Use a Google Cloud project** sign-in. Refer to [`customModelsConfig` and `gcp`](https://antigravity.google/docs/settings?tab=cli#custommodelsconfig-and-gcp). |

## Notes

- For autocomplete and validation in editors such as VS Code, add `"$schema": "https://antigravity.google/schemas/v1/settings.json"` at the top of the file (https://antigravity.google/docs/settings?tab=cli#editor-autocomplete-and-validation).
- **Enable Telemetry** in `/config` has no `settings.json` key: the CLI saves that choice with your account.
- How the CLI reads and saves the file, and the object-valued keys, are documented at https://antigravity.google/docs/settings?tab=cli.
- `modelProvider: "gemini"` with `GEMINI_API_KEY` sends requests to the Gemini API directly; the Gemini API itself is covered by google-gemini-api, and the separate Gemini CLI (`gemini`) by google-gemini-cli.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/reference (retrieved 2026-12-07)

## Related

- [reference-flags-subcommands.md](./reference-flags-subcommands.md)
- [modes.md](./modes.md)
- [settings-and-tips.md](./settings-and-tips.md)
