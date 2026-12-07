---
source: https://dev.meta.ai/docs/muse-code/rewind
---

# Rewind a conversation

Return to an earlier message when you want to take the conversation in a different direction. Rewind creates a retained conversation branch and restores the selected message as an unsent draft.

## Signature / Usage

Once the current turn has finished, open the rewind picker by running `/rewind` or pressing `Esc` twice in quick succession from an empty composer. The first `Esc` shows **Esc again to rewind**.

```text
A → B → C
```

If you rewind to `B`, Muse Code creates a child session with the context before `B`:

```text
Branch context: A
Composer draft: B
```

## Options / Props

| Label | Meaning |
| --- | --- |
| Exact | Muse Code can recreate the branch and restore the selected input without known loss. |
| Review required | Muse Code can create the branch, but part of the selected input is unavailable. The action screen describes the missing attachment or skill. Replace or remove any missing-content marker before you submit the restored draft. |
| Blocked | Muse Code cannot prove that the branch would preserve valid history. Select the row to read the reason. Pressing `Enter` does not continue from a blocked row. |

## Notes

- Picker: select a previous message with `Up` and `Down` (also `Ctrl+P`, `Ctrl+N`, `Home`, `End`); `Enter` opens the action screen; review warnings, leave **Rewind conversation** selected, press `Enter` again; edit the restored message and submit. `Esc` leaves the picker; from the action screen, `Esc` returns to the picker, or select **Never mind**.
- Both entry points require the idle main conversation. The double-`Esc` gesture also needs an empty composer: an `Esc` that interrupts a running turn, closes another surface, or acts on a draft does not start the gesture.
- The selected input is not submitted automatically. The source session keeps `A → B → C` and remains available through `/resume`. The child is a normal retained session. Muse Code displays a divider `• You're continuing from this point in a new conversation`; earlier scrollback stays visible, but only the history before the selected input enters the child model's context.
- Rewind changes conversation history only. It does not restore, revert, or delete workspace files. Shell commands, subagents, workflows, approvals, or deliveries that still belong to the source session continue there; the action screen warns when active background work is detected. The new branch does not receive those live task handles. Restore code separately with your source-control tools.
- Rewind uses complete top-level turn boundaries. Mid-turn steering, pending queued input, local slash commands, and active turns are not separate rewind points.
- A point can also be blocked when: it is older than retained history; the conversation contains Goal history that cannot cross the selected boundary; a required attachment in the retained prefix is unavailable; the retained tool history cannot be replayed safely; the original input or plugin binding cannot be reconstructed safely.
- Older sessions can contain messages that predate rewind support; Muse Code identifies those in the picker or explains that there are no supported rewind points.
- Rewind is available only in interactive terminal sessions with session logging enabled; unavailable with `muse --no-session-log`.
- Muse Code rewind is distinct from Claude Code checkpoint/rewind (anthropic-claude-code), which this page does not describe.
- Source: https://dev.meta.ai/docs/muse-code/rewind (retrieved 2026-12-07)

## Related

- [session-management.md](./session-management.md)
- [background-tasks.md](./background-tasks.md)
- [session-messaging.md](./session-messaging.md)
