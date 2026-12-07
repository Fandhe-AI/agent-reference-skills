---
source: https://geminicli.com/docs/cli/session-management
---

# Session management

Sessions save conversation history automatically so you can resume, browse, delete, and configure retention and length limits.

## Signature / Usage

Resume the latest session, by index, or by ID:

```bash
gemini --resume
```

```bash
gemini --resume 1
```

```bash
gemini --resume a1b2c3d4-e5f6-7890-abcd-ef1234567890
```

Open the Session Browser:

```text
/resume
```

Manual chat checkpoints:

```text
/resume save decision-point
/resume list
/resume resume decision-point
```

List and delete sessions:

```bash
gemini --list-sessions
```

Output example:

```text
Available sessions for this project (3):

  1. Fix bug in auth (2 days ago) [a1b2c3d4]
  2. Refactor database schema (5 hours ago) [e5f67890]
  3. Update documentation (Just now) [abcd1234]
```

```bash
gemini --delete-session 2
```

Retention policy in `settings.json`:

```json
{
  "general": {
    "sessionRetention": {
      "enabled": true,
      "maxAge": "30d",
      "maxCount": 50
    }
  }
}
```

Session length limit:

```json
{
  "model": {
    "maxSessionTurns": 100
  }
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `general.sessionRetention.enabled` | boolean | `true` | Master switch for session cleanup. |
| `general.sessionRetention.maxAge` | string | `"30d"` | Duration to keep sessions (for example, "24h", "7d", "4w"). Older sessions are deleted. |
| `general.sessionRetention.maxCount` | number | undefined (unlimited) | Maximum number of sessions to retain. The oldest sessions exceeding this count are deleted. |
| `general.sessionRetention.minRetention` | string | `"1d"` | Minimum retention period (safety limit). Sessions newer than this are never deleted by automatic cleanup. |
| `model.maxSessionTurns` | number | `-1` (unlimited) | Maximum number of turns (user and model exchanges) in a single session. |

## Notes

- Automatic saving: the complete conversation history is recorded, including prompts and responses, all tool executions (inputs and outputs), token usage statistics (input, output, cached, etc.), and assistant thoughts and reasoning summaries (when available).
- Location: `~/.gemini/tmp/<project_hash>/chats/`, where `<project_hash>` is a unique identifier based on the project's root directory. Sessions are project-specific.
- Session Browser actions: browse, preview (date, message count, first user prompt), search (press `/`, then type to filter by ID or content), select (**Enter**), exit (**Esc**), delete (**x**).
- When typing `/resume` (or `/chat`) in slash completion, commands are grouped under titled separators: `-- auto --` (session browser; `list` is selectable and opens the browser) and `-- checkpoints --` (manual tagged checkpoint commands). Unique prefixes such as `/resum` and `/cha` resolve to the same grouped menu.
- Compatibility aliases: `/chat ...` works for the same commands; `/resume checkpoints ...` also remains supported during migration.
- Parallel sessions: use Git worktrees to give each Gemini session its own copy of the codebase.
- By default, old sessions are cleaned up automatically (default policy: retain 30 days). Deleting a session also removes associated data, including implementation plans, task trackers, tool outputs, and activity logs. Configure via `/settings` or by editing `settings.json`.
- When `maxSessionTurns` is reached: interactive mode shows an informational message and stops sending requests (start a new session manually); non-interactive mode exits with an error.
- This is Gemini CLI's session store, distinct from Claude Code sessions (anthropic-claude-code), OpenAI Codex (openai-codex) and OpenCode sessions (opencode-usage).
- Source: https://geminicli.com/docs/cli/session-management (v0.72.1)

## Related

- [session-management-tutorial.md](./session-management-tutorial.md)
- [memory-management.md](./memory-management.md)
