---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Session commands

Slash commands for sessions, context, goals, loops and background tasks, plus parallel sessions.

## Signature / Usage

### Start, switch and branch sessions

```
/new       # start a fresh session, keep the terminal scrollback
/clear     # start a fresh session and wipe the scrollback
/name      # show or rename this session
/resume    # pick a retained session to resume (this workspace)
/resume --last   # resume the most recent session in this workspace
/fork      # branch a new session from the current point
```

### Side conversations

```
/side              # open a side conversation
/side <prompt>     # open one and send the first message
/btw <prompt>      # alias for /side
```

### Control the context

```
/compact            # summarize prior context to reclaim room
/recap              # show a summary of recent activity
/export transcript  # write the on-screen conversation to a .txt
/export trajectory  # write the full session log to JSON
/copy               # copy the last response to the clipboard
```

### Goals and loops

```
/goal <objective>       # set the session goal
/goal                   # show the current goal
/goal edit <objective>  # revise it
/goal pause             # pause goal tracking
/goal resume            # resume it
/goal clear             # drop the goal
```

```
/loop 10m /run-tests          # every 10 minutes, run the /run-tests skill
/loop "0 9 * * 1-5" standup   # weekdays at 9am (5-field cron)
```

### Background tasks

```
/tasks      # open the Tasks drawer
/subagents  # view running and past subagents
/stop       # stop applicable background work
```

### Voice

```
/voice status   # show voice status
/voice debug    # toggle voice diagnostics
```

### Rewind

`/rewind`

### Resume and fork from a shell

`muse resume <fork-id>`

`muse resume <name>`

### Run parallel sessions

```bash
cd /path/to/your/project
muse
```

```text
/name implementation-482731
```

```bash
muse -w
```

## Notes

- `/export` also takes `--out <path>` and `--redacted`.
- `/rewind` changes conversation history only; workspace files are not restored.
- Other commands: `/help`, `/keymap`, `/models`, `/effort`, `/settings`, `/login`, `/upgrade`, `/mcp`, `/workflows`, `/plugins`, `/cron`, `/theme`, and `/onboarding` (`/onboarding` shows the 1.5.5 first-start welcome again; changelog only).
- Session messaging is unavailable on Windows; session names are 3-32 characters of lowercase letters, digits and single hyphens.
- Slash commands here are Muse Code's own and differ from Claude Code, OpenAI Codex and OpenCode slash commands.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [workflows.md](./workflows.md)
- [../references/usage/slash-commands.md](../references/usage/slash-commands.md)
- [../references/usage/session-messaging.md](../references/usage/session-messaging.md)
