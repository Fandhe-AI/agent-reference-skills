---
source: https://geminicli.com/docs/reference/commands
---

# Slash commands: session and history

Built-in `/` commands for conversation context, checkpoints, resuming, rewinding, statistics and exiting.

## Signature / Usage

```text
/chat share file.md
/chat share file.json
/resume delete <tag>
/restore [tool_call_id]
/quit --delete
/exit --delete
/stats heatmap [today|yesterday|YYYY-MM-DD]
```

## Options / Props

| Command | Description |
| --- | --- |
| `/chat` | Alias for `/resume`. Both commands now expose the same session browser action and checkpoint subcommands. |
| `/clear` | Clear the agent conversation context (active conversation history) and start a new session, in addition to clearing the visible terminal screen, history, and scrollback within the CLI. |
| `/compress` | Replace the entire chat context with a summary. This saves on tokens used for future tasks while retaining a high level summary of what has happened. |
| `/copy` | Copies the last output produced by Gemini CLI to your clipboard, for easy sharing or reuse. |
| `/quit` (or `/exit`) | Exit Gemini CLI. Flag `--delete` (optional): exit and permanently delete the current session's history and temporary files (chat recording, tool outputs). |
| `/restore` | Restores the project files to the state they were in just before a tool was executed. If run without a tool call ID, it will list available checkpoints to restore from. |
| `/rewind` | Navigates backward through the conversation history, letting you review past interactions and potentially revert both chat state and file changes. Press **Esc** twice as a shortcut. |
| `/resume` | Browse and resume previous conversation sessions, and manage manual chat checkpoints. |
| `/stats` | Display detailed statistics for the current Gemini CLI session. |

### /chat and /resume sub-commands

| Sub-command | Description |
| --- | --- |
| `list` | Lists available tags for manually saved checkpoints. Only chats saved within the current project are listed (chat history is project-scoped). |
| `save <tag>` | Saves the current conversation history. You must add a `<tag>` for identifying the conversation state. |
| `resume <tag>` | Resumes a conversation from a previous save (`/resume` also accepts the alias `load`). Only chats saved within the current project can be resumed. |
| `delete <tag>` | Deletes a saved conversation checkpoint. Equivalent: `/resume delete <tag>`. |
| `share [filename]` | Writes the current conversation to a provided Markdown or JSON file. If no filename is provided, then the CLI will generate one. |
| `debug` | Export the most recent API request as a JSON payload (for `/resume`: nightly builds). |

`/resume checkpoints ...` is still accepted as a compatibility alias for the same checkpoint commands.

### /stats sub-commands

| Sub-command | Description |
| --- | --- |
| `session` | Show session-specific usage statistics, including duration, tool calls, and performance metrics. This is the default view. |
| `model` | Show model-specific usage statistics, including token counts and quota information. |
| `tools` | Show tool-specific usage statistics. |
| `heatmap` | Show a calendar heatmap of daily token usage across local chat sessions, with an optional day breakdown. |

## Notes

- Menu layout when typing `/chat` (or `/resume`): `-- auto --` with `list` (opens the auto-saved session browser), and `-- checkpoints --` with `list`, `save`, `resume`, `delete`, `share` (manual tagged checkpoints). Unique prefixes (for example `/cha` or `/resu`) resolve to the same grouped menu.
- Default checkpoint locations: Linux/macOS `~/.gemini/tmp/<project_hash>/`; Windows `C:\Users\<YourUsername>\.gemini\tmp\<project_hash>\`. Chats are saved into a project-specific directory, determined by where you run the CLI. To resume a chat from a different project, run Gemini CLI from that project's directory.
- Manual checkpoints are separate from automatic checkpoints created before file modifications (see the Checkpointing documentation).
- `/clear`: **Ctrl+L** only clears the terminal display and redraws the UI, preserving the active conversation context; use `/clear` to start a new session.
- `/copy`: local sessions use system clipboard tools (pbcopy/xclip/clip); remote sessions (SSH/WSL) use OSC 52 and require terminal support. On Linux it requires `xclip` or `xsel`.
- `/restore` is only available if checkpointing is configured via settings.
- `/resume` features: interactive session browser (timestamps, message counts, first user message), delete from the browser, search with `/`, sort by date or message count. All conversations are automatically saved as you chat.
- `/rewind` lets you choose to rewind history only, revert code changes only, or both.
- These are Gemini CLI slash commands; they are distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) commands of the same names.
- Source: https://geminicli.com/docs/reference/commands (v0.72.1, retrieved 2026-12-07)

## Related

- [slash-commands-management.md](./slash-commands-management.md)
- [slash-commands-general.md](./slash-commands-general.md)
- [keyboard-shortcuts.md](./keyboard-shortcuts.md)
