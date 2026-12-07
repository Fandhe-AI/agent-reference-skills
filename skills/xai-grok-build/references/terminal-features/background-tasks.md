---
source: https://docs.grok.com/build/features/background-tasks
---

# Background tasks

Grok can run commands, subagents, and monitors in the background while the conversation continues.

## Signature / Usage

`/loop` runs a prompt on a recurring interval:

```text
/loop 5m Check if the test suite passes and report any failures
```

The interval can be any length, such as `30s` or `2h`. Leave it out and the agent sets its own pace. The prompt fires immediately, then repeats; each firing is a new agent turn. A loop runs until you ask the agent to stop it.

## Notes

- Press `Ctrl+G` to open the tasks pane listing everything currently running, or run `/tasks` for a snapshot in the scrollback; press `Ctrl+B` to demote a running foreground command to the background instead of waiting for it.
- This is separate from the agent's todos (`Ctrl+T` on the agent screen), which track planned multi-step work rather than running processes.
- Background commands: the agent starts dev servers, builds, and other long-running commands as background tasks on its own, and collects their output when needed. Ask for it directly ("run the dev server in the background") or let the agent decide. In the scrollback, select a background task and press `x` to kill it.
- Monitors: for real-time event streams rather than periodic checks, the agent can attach a monitor to a script; each line the script prints becomes a notification in the conversation. Ask for one when you want to watch a log, a CI run, or a port ("watch the deploy logs and tell me if anything errors"). Keep monitor scripts selective, because every output line interrupts the conversation.
- Prompt queue: prompts submitted while a turn is running are queued, not dropped. `Ctrl+;` toggles the queue panel and `/queue` lists it. With the panel focused, you can edit, reorder, delete, or send a queued prompt.
- Grok Build's background tasks are a separate product feature from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill) background features.
- Source: https://docs.grok.com/build/features/background-tasks (retrieved 2026-12-07)

## Related

- [Sessions](./sessions.md)
- [Subagents](./subagents.md)
