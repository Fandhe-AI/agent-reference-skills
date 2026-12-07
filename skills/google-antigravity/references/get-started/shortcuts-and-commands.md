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

### IDE authentication configuration (`auth.type`)

| Auth type (`auth.type`) | Account tier | Description |
| --- | --- | --- |
| `"oauth-personal"` | Individual Google Accounts | Authenticates personal Free, Pro, and Ultra plans. |
| `"oauth-business"` | Gemini Enterprise (Preview) | Authenticates corporate identity with `gcp.project` and `gcp.location`. |
| `"gemini-api-key"` | Gemini API | Authenticates using a Gemini API key. |
| `"agent-platform"` | Agent Platform (Preview) | Authenticates with Gemini Enterprise Agent Platform via API key or ADC. |

## Notes

- Source inconsistency kept verbatim: this table marks `oauth-business` as "Gemini Enterprise (Preview)", while other pages describe enterprise support in IDE extensions as GA in VS Code, Visual Studio, JetBrains, Zed, Xcode, and Eclipse.
- The Quickstart's "Additional resources" cards link to: Learn with Antigravity, Features guide, Permissions, Choose a model (App); Best practices, CLI troubleshooting, CLI reference (CLI); IDE extensions overview, Visual Studio Code, IntelliJ-based IDEs, Enterprise governance (IDEs); SDK quickstart, Authentication, Models and configuration, API reference (SDK).
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-07)

## Related

- [Start a project](./start-a-project.md)
- [Cheat sheet: App](./cheatsheet-app.md)
- [Cheat sheet: CLI](./cheatsheet-cli.md)
