---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Slash commands and steering a running turn

Run `muse` in a project to get a terminal UI. Type a prompt to start a turn and steer it with slash commands and keys.

## Signature / Usage

```
/new       # start a fresh session, keep the terminal scrollback
/clear     # start a fresh session and wipe the scrollback
/name      # show or rename this session
/resume    # pick a retained session to resume (this workspace)
/resume --last   # resume the most recent session in this workspace
/fork      # branch a new session from the current point
```

Type `/` in the composer to open the command palette. Keep typing to filter. Every command on the source page is built in; run `/help` to see the full set in your workspace, and `/keymap` for keyboard shortcuts.

A command is either **safe to run mid-turn** or **held until the turn ends**. The UI tells you which when a run is active. A few commands are unavailable inside a side conversation, and say so when you try them.

### Steer a running turn

While a turn is running:

- **`Enter` (steer)**: submit text to *inject into the turn in progress*. The agent applies it on its next step.
- **`Alt+Enter` (queue)**: hold your text for the *next* turn instead of the current one.
- **`Esc` (interrupt)**: cancel the current turn. `Esc` stops the turn only. It does **not** stop background terminals or subagents.
- **`Esc` on an empty composer (retract)**: pull the most recently queued instruction back into the composer to edit or drop it. Repeat to retract older ones. Only the newest eligible item is retractable at a time.

`Ctrl+C` also interrupts, but only from an empty composer. With text in the composer, it clears the input instead.

## Options / Props

| Key | Action |
| --- | --- |
| `Enter` | Steer: inject text into the turn in progress |
| `Alt+Enter` | Queue: hold text for the next turn |
| `Esc` | Interrupt the current turn |
| `Esc` (empty composer) | Retract the most recently queued instruction |
| `Ctrl+C` | Interrupt from an empty composer; clears input otherwise |

## Notes

- If you interrupt a turn while background work is still running, Muse Code sets a reminder to run `/stop`. `Esc` interrupts the turn, and `/stop` stops background processes.
- Muse Code is a different product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage); their slash commands are not interchangeable.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-24)

## Related

- [session-management.md](./session-management.md)
- [background-tasks.md](./background-tasks.md)
