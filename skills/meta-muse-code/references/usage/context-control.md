---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Control the context

Commands that manage what the model sees and let you save what it produced.

## Signature / Usage

```
/compact            # summarize prior context to reclaim room
/recap              # show a summary of recent activity
/export transcript  # write the on-screen conversation to a .txt
/export trajectory  # write the full session log to JSON
/copy               # copy the last response to the clipboard
```

## Options / Props

| Command | Description |
| --- | --- |
| `/compact` | Replaces earlier model-visible history with an LLM-generated summary to reclaim context room |
| `/recap` | Renders a short summary of what happened since the last recap |
| `/export` | Saves a session as `transcript` or `trajectory`; bare `/export` opens a chooser |
| `/export --out <path>` | Pick a location |
| `/export --redacted` | Scrub secret-shaped strings |
| `/copy` | Copies the markdown of the last completed response to your clipboard |

## Notes

- `/compact` is **lossy** for the model's context (summarized, not verbatim), but does **not** clear your on-screen scrollback. Muse Code also compacts automatically when context fills. A manual `/compact` never counts against the auto-compaction budget. Compaction fires the `PreCompact` and `PostCompact` hooks.
- `/recap` needs new activity to summarize, and runs between turns, not during one. Muse Code also shows a recap automatically when you come back after 2 minutes away, once the session has at least 2 of your messages. If a run is still going when you come back, the recap appears when that run finishes. A recap is a summary cell only. It doesn't change the model's context.
- `/export transcript` writes a human-readable `conversation-<stamp>.txt` of the on-screen conversation; `trajectory` writes the full session log as JSON (the same document the `muse export` CLI produces for the current session).
- Muse Code hooks are distinct from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex and OpenCode hooks.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-07)

## Related

- [session-model.md](./session-model.md)
- [session-management.md](./session-management.md)
