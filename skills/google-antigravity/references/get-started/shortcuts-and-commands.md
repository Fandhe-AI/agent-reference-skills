---
source: https://antigravity.google/docs/getting-started
---

# Quickstart Shortcuts and Commands

Navigation shortcuts and core slash commands for the App, common CLI commands and keyboard shortcuts, and the first-run resources listed in the quickstart.

## Signature / Usage

Common CLI launch forms:

```bash
agy
agy -i "prompt"
agy -p "prompt"
```

## Options / Props

### Antigravity App navigation shortcuts

| Action | macOS | Windows / Linux | Description |
| --- | --- | --- | --- |
| **Conversation picker** | Cmd + K | Ctrl + K | Search past conversations by title or full text and switch to one |
| **File search** | Cmd + P | Ctrl + P | Search files in the current project by name and open one |
| **Commands** | Cmd + Shift + P | Ctrl + Shift + P | Search and run app commands |
| **Find** | Cmd + F | Ctrl + F | Find text in the current conversation or open file |
| **Focus input** | Cmd + L | Ctrl + L | Jump cursor focus directly into the message box |
| **New conversation** | Cmd + N | Ctrl + N | Start a fresh autonomous agent session |
| **Previous or next conversation** | Option + Up / Down | Alt + Up / Down | Move to the previous or next conversation in the sidebar |

### Core slash commands (App)

| Command | Description |
| --- | --- |
| `/goal` | Runs the task autonomously until completion without pausing for intermediate input. |
| `/grill-me` | Prompts the agent to interview you about requirements before beginning implementation. |
| `/schedule` | Runs an instruction as a one-time delayed task or recurring cron schedule. |
| `/browser` | Delegates live UI testing, screenshots, and web inspection to the browser subagent (built-in browser on personal accounts `v2.30.0+`, or Google Chrome). |
| `/plugin` | Manages installed Marketplace plugins or creates and configures custom plugin bundles. |

### Common CLI commands

| Command | Description |
| --- | --- |
| `agy` | Launches the interactive TUI in the current directory. |
| `agy --hub` | Serves the Antigravity Web UI on `http://localhost:4400` (`v1.6.0+`; override with `--hub-port`). |
| `agy -i "prompt"` | Launches an interactive session with an initial prompt. |
| `agy -p "prompt"` | Runs a single prompt non-interactively and prints the response. |
| `/agents` | Switches between active background subagents. |
| `/statusline` | Toggles or configures the terminal status line display. |
| `/usage` | Displays current model credit consumption and quota limits. |
| `/exit` | Closes the TUI and restores your original shell session. |

### CLI keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl + R | Open the **Artifact Review** screen to inspect plans and diffs |
| Tab | Inspect file diffs and tool execution details |
| Ctrl + C | Interrupt current agent generation |
| Ctrl + O | Expand or collapse active tool execution pill |
| Ctrl + D | Exit the active Antigravity CLI session |
| Esc | Exit diff inspector or close active overlay |

### ACP sign-in methods

| Method | ID |
| --- | --- |
| Continue with Google (personal Google Accounts and Gemini Enterprise) | `oauth-personal` |
| Gemini API key | `gemini-api-key` |
| Gemini Enterprise Agent Platform | `agent-platform` |
| Log in from the terminal | `terminal-login` |

## Notes

- The ACP sign-in methods come from https://antigravity.google/docs/ide/extensions/acp (retrieved 2026-12-23); the earlier `auth.type` table is no longer in the official docs.
- The Quickstart's "Additional resources" cards link to: Learn with Antigravity, Features guide, Permissions, Choose a model (App); Best practices, CLI troubleshooting, CLI reference (CLI); IDE extensions overview, Visual Studio Code, IntelliJ-based IDEs, Enterprise governance (IDEs); SDK quickstart, Authentication, Models and configuration, API reference (SDK).
- The Mobile, Web, and SDK tables of the Quickstart aren't covered here; the per-editor table is in install-ide-extensions.md.
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-23)
- Tables with added or changed rows re-synced with https://antigravity.google/docs/getting-started (retrieved 2026-12-26).

## Related

- [Start a project](./start-a-project.md)
- [Cheat sheet: App](./cheatsheet-app.md)
- [Cheat sheet: CLI](./cheatsheet-cli.md)
