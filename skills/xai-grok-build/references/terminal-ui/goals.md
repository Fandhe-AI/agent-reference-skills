---
source: https://docs.grok.com/build/modes-and-commands#goals
---

# Goals (`/goal`)

`/goal` gives Grok an objective and lets it work toward it across many rounds, without you prompting each step. Goals work best for long-running, hard tasks with measurable success criteria.

## Signature / Usage

Say what "done" looks like, so there is something concrete to check the work against.

```text
/goal [objective]. Keep going until [verifiable end state].
```

Weak: no way to tell when it's done.

```text
/goal Migrate the auth module to the new API
```

Strong: clear finish line and limits.

```text
/goal Migrate auth to the new API until tests pass; keep public endpoints.
```

## Options / Props

| Command | What it does |
| ------- | ------------ |
| `/goal <objective>` | Start a goal. |
| `/goal` or `/goal status` | Show the goal, its status, tokens used, and time elapsed. |
| `/goal pause` | Pause the goal. A goal can't be removed, so this is how you stop one. |
| `/goal resume` | Continue a paused goal. |

## Notes

- After every round, Grok checks its progress and decides whether to keep working, stop because it needs something from you, or treat the goal as done.
- When the goal looks done, Grok audits its own work against the objective before it marks the goal complete.
- If the goal stalls for several rounds in a row, it pauses. `/goal resume` continues it.
- `GROK_GOAL=0` (or `[goal] enabled`) removes `/goal`; see the settings pages.
- Source: https://docs.grok.com/build/modes-and-commands#goals (retrieved 2026-12-07)

## Related

- [Slash commands](https://docs.grok.com/build/modes-and-commands)
- [Environment variables](https://docs.grok.com/build/settings/reference#environment-variables)
- [Keyboard shortcuts](https://docs.grok.com/build/keyboard-shortcuts)
