---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Session management and side conversations

Start, switch, name and branch sessions, and open a short side conversation without changing the main thread.

## Signature / Usage

```
/side              # open a side conversation
/side <prompt>     # open one and send the first message
/btw <prompt>      # alias for /side
```

Muse Code seeds a side conversation from the main session's history, but runs it as its own thread. It snapshots your main transcript and any in-flight run, and sets them aside. Press `Ctrl+C` to return to the main thread. Muse Code restores it exactly, including a run that finished while you were away.

You can have one side conversation open at a time. While you're in it, `/side`, `/fork`, `/new`, `/clear`, and `/resume` are unavailable. Return to the main chat first. `/copy` works and copies the side transcript.

## Options / Props

| Command | Description |
| --- | --- |
| `/new` | Start a fresh session, keep the terminal scrollback |
| `/clear` | Start a fresh session and wipe the scrollback |
| `/name` | Show the session name; `/name <name>` assigns one |
| `/resume` | Reopen a retained session (scoped to the current workspace) |
| `/resume --last` | Resume the most recent session in this workspace |
| `/fork` | Branch a new session from the current point |

## Notes

- Each run is an append-only event log.
- **`/new` vs `/clear`**: both begin a new session. The conversation, in-session context, token counts, goal, and tasks all reset. The only difference is your terminal scrollback: `/new` keeps it on screen, and `/clear` clears it. Neither changes on-disk memory or rules.
- **`/name`**: shows the current session name or assigns one with `/name <name>`. A stable name lets other live sessions find this one through session messaging.
- **`/resume`**: reopens a retained session and continues it. Resume is scoped to the current workspace and relaunches the session rather than swapping it in place, so expect a brief transition.
- **`/fork`**: branches a *new* session from the current session's latest stable point. The source session stays active and unchanged, and the fork doesn't take over your view. Continue the fork later with `muse resume <fork-id>`.
- To branch from an earlier user message, run `/rewind` or press `Esc` twice from an idle, empty composer. Rewind restores the selected message as an unsent draft in a new retained session and leaves workspace files unchanged.
- To keep independent sessions active at the same time, start Muse Code in separate terminals.
- Sessions here are Muse Code's own; they are unrelated to Claude Code, OpenAI Codex or OpenCode sessions.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-07)

## Related

- [rewind.md](./rewind.md)
- [session-messaging.md](./session-messaging.md)
- [session-model.md](./session-model.md)
