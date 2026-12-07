---
source: https://geminicli.com/docs/cli/tutorials/session-management
---

# Manage sessions and history (tutorial)

Resume the last session, browse and delete past sessions, rewind conversation and code with `/rewind`, and fork conversations with checkpoints.

## Signature / Usage

Resume the most recent session:

```bash
gemini -r
```

List and delete sessions from the command line:

```bash
# List all sessions with their IDs
gemini --list-sessions

# Delete a specific session by ID or index
gemini --delete-session 1
```

Delete the current session on exit:

```text
/exit --delete
```

Browse past sessions interactively:

```text
/resume
```

Fork a conversation at a decision point:

```text
/resume save decision-point
```

```text
/resume resume decision-point
```

## Options / Props

### Rewind choices

| Choice | Description |
|--------|-------------|
| Rewind conversation | Only remove the chat history. The files stay changed. |
| Revert code changes | Keep the chat history but undo the file edits. |
| Rewind both | Restore everything to exactly how it was. |

## Notes

- Prerequisites: Gemini CLI installed and authenticated; at least one active or past session.
- `--resume` (or `-r`) restores chat history and memory. `/resume` opens a searchable list showing a timestamp (for example "2 hours ago"), the first user message, and the number of turns; press **Enter** to load a session.
- In the `/resume` browser, press **x** on a session to permanently delete it.
- `/exit --delete` removes the current session's conversation history and tool output files before exiting; useful for privacy-sensitive or one-off tasks.
- Rewind is like `Ctrl+Z` for the workflow: type `/rewind` or press **Esc** twice, select the point before the undesired changes, then choose what to revert.
- Forking: get to a decision point, save with `/resume save decision-point`, try a first approach, later use `/resume resume decision-point` to branch from that moment without losing original work.
- This is Gemini CLI's session system, distinct from Claude Code resume / rewind (anthropic-claude-code) and OpenAI Codex sessions (openai-codex).
- Source: https://geminicli.com/docs/cli/tutorials/session-management (v0.72.1)

## Related

- [session-management.md](./session-management.md)
- [task-planning.md](./task-planning.md)
- [memory-management.md](./memory-management.md)
