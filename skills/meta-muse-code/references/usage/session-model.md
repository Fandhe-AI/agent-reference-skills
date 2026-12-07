---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# How sessions work

Muse Code records every run as an append-only event log: model calls, tool calls and their results, and approval decisions.

## Signature / Usage

Interactive session without a retained log:

```text
muse --no-session-log
```

Headless run without a retained log:

```text
muse exec --no-session-log
```

## Notes

- Because the session is event-sourced, an interrupted or crashed run replays cleanly on `/resume`. It rebuilds the conversation, closes the interrupted turn, and continues.
- Treat a resumed destructive step as "verify, then continue." Resume does **not** de-duplicate work that was in flight. Muse Code records a side effect interrupted mid-execution (for example a `write_file` that partially landed) with an **unknown** outcome, and tells the agent to verify the actual state before it retries.
- The same log powers `/export trajectory` and post-hoc inspection with `muse trace inspect`.
- `--no-session-log` forfeits resume, trajectory export and reattach, automatic retained-session naming and peer messaging, and retained workflow recovery.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-07)

## Related

- [session-management.md](./session-management.md)
- [context-control.md](./context-control.md)
