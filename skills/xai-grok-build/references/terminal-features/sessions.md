---
source: https://docs.grok.com/build/features/sessions
---

# Sessions

Grok saves every conversation to disk automatically: prompts, responses, and tool calls. Sessions work the same in the TUI, headless mode, and over ACP.

## Signature / Usage

In the TUI, `/resume` opens a picker of recent sessions for the current workspace; the welcome screen lists them too. From the command line:

```bash
grok --resume <session-id>   # a specific session
grok --resume                # the most recent for this directory
grok -c                      # shorthand: continue the most recent
```

In headless mode, read the session ID back from JSON output and pass it to `-r` to build multi-step automations:

```bash
grok -p "Start the refactor" --output-format json | jq -r '.sessionId'
```

## Options / Props

Housekeeping commands:

| Command | What it does |
| ------- | ------------ |
| `/sessions` | Switch, rename, or close active sessions |
| `/rename <title>` | Rename the current session (alias `/title`) |
| `grok sessions list` | List recent sessions for this directory |
| `grok sessions search <query>` | Search session titles and prompts |
| `grok sessions delete <id>` | Permanently delete a session |
| `grok export <id> [file]` | Export a transcript as Markdown (`--clipboard` to copy) |

## Notes

- `-s, --session-id` names a new session with a UUID you supply; it does not resume existing ones. To branch a resumed session instead of continuing it, add `--fork-session`.
- Forking: `/fork [directive]` branches the current session into a peer that starts from a copy of the conversation. Pass `--worktree` or `--no-worktree` to choose whether the fork runs in an isolated copy of the repository.
- Rewinding: `/rewind` (or `Esc Esc` while idle) lists a rewind point per prompt. Selecting one truncates the conversation to that point and drops later turns. Rewind leaves files on disk as they are, so changes made after that point stay; revert them with git if needed.
- Compacting: `/compact [context]` compresses the conversation history to reclaim context window, with optional instructions about what to preserve. Grok also auto-compacts as the context window fills; check usage with `/context` or `/session-info`.
- Todos: for multi-step work, the agent keeps a structured todo list with statuses pending, in progress, completed, and cancelled. On the agent screen, press `Ctrl+T` to view the todo pane. The list is part of the session: resume the same session and the todos return with their last statuses. Todos are separate from background tasks.
- Grok Build sessions are a separate product feature from Claude Code sessions (anthropic-claude-code skill), OpenAI Codex (openai-codex skill), and OpenCode sessions (opencode-usage skill); session IDs and storage are not interchangeable.
- Source: https://docs.grok.com/build/features/sessions (retrieved 2026-12-07)

## Related

- [Background tasks](./background-tasks.md)
- [Worktrees](./worktrees.md)
- [Cloud send](./cloud-send.md)
