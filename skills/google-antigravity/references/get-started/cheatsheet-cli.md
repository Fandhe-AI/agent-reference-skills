---
source: https://antigravity.google/docs/cheatsheet
---

# Cheat Sheet: Antigravity CLI

Launch commands, prompt prefixes, keyboard shortcuts, and CLI-only slash commands for `agy`.

## Signature / Usage

Run `agy` from your shell to start an interactive session, resume work, or run a one-off prompt non-interactively:

```text
agy
agy -i "fix the failing test"
agy -p "summarize git diff"
agy -c
agy --conversation <id>
agy --mode plan
agy --model <name> --effort high
agy --sandbox
```

To see the active list of shortcuts, press ? in an empty prompt box. CLI shortcuts use the same Ctrl bindings on macOS, Windows, and Linux (on macOS, Cmd + V also pastes clipboard images alongside Ctrl + V). On macOS, Alt shortcuts use the Option key and work out of the box without enabling **Use Option as Meta key** in your terminal (set `AGY_CLI_MAC_OPTION_AS_ALT=0` to restore default macOS Option symbols).

To change a shortcut, run `/keybindings` to open `~/.gemini/antigravity-cli/keybindings.json` in your editor.

## Options / Props

### Launch commands and flags

| Command | What it does |
| --- | --- |
| `agy` | Start an interactive CLI session in the current directory. |
| `agy --hub` | Serve the Browser web UI (`--hub`) on `http://localhost:4400` (`v1.6.0+`). |
| `agy agentview` | Open Agent View to monitor, search, and triage parallel CLI conversations (`v1.6.0+`). |
| `agy -i "fix the failing test"` | Run an initial prompt interactively and keep the session open. |
| `agy -p "summarize git diff"` | Run a single prompt in headless mode and print the response (`--output-format json` for JSON). |
| `agy -c` | Continue the most recent conversation (`--continue`). |
| `agy --conversation <id>` | Resume a specific saved conversation by ID. |
| `agy --mode plan` | Launch in a specific execution mode (`accept-edits`, `auto`, or `plan`). |
| `agy --model <name> --effort high` | Pick a model (`agy models`) and reasoning effort on launch. |
| `agy --sandbox` | Enable the OS terminal sandbox for the session. |
| `agy mcp` / `agy plugin` / `agy update` | Manage MCP servers, manage plugins, or update the CLI. |

### Prompt box prefixes

| Type | Result |
| --- | --- |
| `/` | Opens the list of slash commands and skills. |
| `@` | Suggests files and directories to mention, rules, and subagents at the start of a prompt. |
| `!` | In an empty prompt box, turns on bash mode. |
| `?` | In an empty prompt box, opens the **Keyboard Shortcuts** list. |
| `\` then Enter | Inserts a new line. |

In bash mode, the CLI runs what you type as a shell command and shows the output in the conversation. Press Esc to leave bash mode. Use `\` then Enter if your terminal doesn't send Shift + Enter.

### While the agent is working

| Key | Action |
| --- | --- |
| Esc | Interrupt the agent, or close the open panel. |
| Alt + M | Send with the opposite **Queued Messages** setting. |
| Ctrl + B twice | Move a running shell command to the background. |
| Alt + J | Jump to the subagent waiting for approval. |
| Ctrl + K | Approve the waiting subagent's request. |
| `/btw` | Ask a read-only side question without interrupting the active turn or adding to history. |

With Alt + M, a message sent while the agent is working is queued if your **Queued Messages** setting sends messages immediately, and sent immediately if the setting queues them.

### Writing prompts

| Key | Action |
| --- | --- |
| Enter | Send your prompt. |
| Shift + Enter / Ctrl + J | Insert a new line (also Alt + Enter). |
| ↑ / ↓ | Browse your prompt history. |
| Ctrl + A / Ctrl + E | Move the cursor to the start or end of the line. |
| Esc twice | Clear a non-empty prompt. On an empty idle prompt, open transcript mode (full-screen) or the chat-only rewind picker (inline mode). |
| Ctrl + G | Edit your prompt in your external editor (`$EDITOR`). |
| Ctrl + V / Alt + V | Paste an image or video from the clipboard. |
| Ctrl + \_ / Ctrl + Shift + \- | Undo your last edit. |
| Ctrl + Shift + Z | Redo the last undone edit. |
| Ctrl + Y | Yank (paste from the kill ring). |

### Agent and session control

| Key | Action |
| --- | --- |
| Esc twice | On an empty idle prompt, open transcript mode (full-screen) or chat-only rewind picker (inline mode; workspace files stay untouched). |
| Ctrl + C | Interrupt the agent. When it’s idle, press twice to exit. |
| Ctrl + D | In an empty prompt box, exit the CLI. On non-empty text, forward delete. |
| Shift + Tab | Cycle through execution modes. |
| Ctrl + O | Expand or collapse details of the agent’s steps. |
| Ctrl + R | Open or close artifact review. |
| Alt + \[ / Alt + \] | Open Agent View or step between list-only, split, and single-conversation layouts (`v1.6.0+`). |
| Alt + S | Open the live swarm board full screen. |
| Alt + X | Dismiss a finished swarm’s status row. |
| F5 | Start or stop voice dictation. |
| F6 / Shift + F6 | Start or mute a live voice call (Shift + F6 toggles mute only). |
| F7 | End a live voice call. |
| Ctrl + L | Clear and refresh the screen. |
| Ctrl + Z | Suspend the CLI on macOS and Linux. Run `fg` in your shell to return. |

### Lists, panels, and confirmations

| Key | Action |
| --- | --- |
| ↑ / ↓ | Move the selection up or down. |
| ← / → | Switch tabs or pages. |
| Tab | Complete the highlighted suggestion, or switch to the next tab. |
| PgUp / PgDn | Scroll one page up or down. |
| Shift + ↑ / Shift + ↓ | Scroll up or down half a page. |
| Ctrl + Home / Ctrl + End | Jump to the top or bottom. |
| F2 | Rename the selected conversation in `/resume`. |
| F4 | Delete the selected conversation in `/resume`. |
| y / n | Approve or reject a tool, command, or artifact confirmation prompt. |
| Shift + A | Approve all generated artifacts in the Review panel. |

### Antigravity CLI slash commands

Available in the CLI (not the App); **Available on** notes when a command also works in IDE extensions.

| Command | What it does | Available on |
| :-- | :-- | :-- |
| `/voice` | Talks with the agent out loud in voice mode, or dictates a prompt with a live transcript. | CLI |
| `/diff` | Shows workspace changes, commit history, and the agent's turns in an interactive diff viewer. | CLI |
| `/context` | Shows how much of the model's context window the conversation uses. | CLI |
| `/resume` | Finds and reopens a past conversation. | CLI |
| `/agents` | Switches between custom agents and monitors background subagents. | CLI |
| `/permissions` | Manages the agent's permission rules in an interactive panel. | CLI |
| `/effort` | Sets how much reasoning effort the model spends, trading speed for depth. | CLI |
| `/statusline` | Turns the status line on or off, or sets a command that renders it. | CLI |
| `/title` | Turns live terminal window titles on or off. | CLI |
| `/usage` | Shows how much of your model quota you've used. | CLI, IDE extensions (JetBrains, Android Studio, Zed, Xcode) |
| `/credits` | Shows your AI credit balance, with links to buy more. | CLI |
| `/changelog` | Opens the Antigravity CLI release notes in your terminal. | CLI |

## Notes

- `/codesearch` is no longer listed here: it was removed from Antigravity CLI. Ask the agent to search your workspace instead.
- Antigravity CLI (`agy`) is a separate product from Gemini CLI (`gemini`, google-gemini-cli skill), Claude Code, OpenAI Codex (openai-codex) and OpenCode (opencode-usage); its slash commands, modes and permissions are Antigravity's own.
- Source: https://antigravity.google/docs/cheatsheet (retrieved 2026-12-23)
- Tables with added or changed rows re-synced with https://antigravity.google/docs/cheatsheet (retrieved 2026-12-26).
- The chat-only rewind picker in inline mode (`Esc` twice) was added in `v1.5.19+`; the official table no longer carries that annotation.

## Related

- [Cheat sheet: App](./cheatsheet-app.md)
- [Cheat sheet: slash commands and customization](./cheatsheet-slash-and-customize.md)
- [Features: Antigravity CLI](./features-cli.md)
- [Antigravity CLI changelog](./changelog-cli.md)
