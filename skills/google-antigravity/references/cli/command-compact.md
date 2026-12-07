---
source: https://antigravity.google/docs/commands/compact
---

# /compact

Summarize the conversation so far into a structured checkpoint so the agent continues from a smaller context window, without starting a new conversation or waiting for automatic compaction.

## Signature / Usage

Compact and stop:

```text
/compact
```

Compact and continue:

```prompt
/compact Keep the OAuth token refresh findings, and now add unit tests for the new middleware.
```

CLI completion marker:

```text
─────────────────────────── Conversation compacted ────────────────────────────
   142 steps summarized · context 182.4k → ~31.2k (5.1k summary) · took 48s
```

Headless:

```bash
agy -c -p "/compact Now run the integration test suite"
```

## Options / Props

Choosing a context command:

| Goal | Command or action | What happens to context |
| --- | --- | --- |
| Keep working on the same task with a smaller context window | `/compact [message]` | Summarizes earlier turns into a checkpoint and continues in the same conversation. |
| Ask a quick tangential question without adding to history | [`/btw <question>`](https://antigravity.google/docs/commands/btw) | Answers in a read-only fork so neither the question nor its tool calls enter the main conversation. |
| Inspect current token usage by category (CLI) | [`/context`](https://antigravity.google/docs/cli/commands/context) | Opens the Context Usage grid, token breakdown, and checkpoint count without modifying history. |
| Undo a wrong turn or failed tangent | `/rewind` (CLI) or **Revert** on an earlier prompt (App) | Rolls the conversation back to an earlier message instead of keeping failed attempts in context. |
| Try an alternative approach in parallel | [`/fork`](https://antigravity.google/docs/fork?tab=cli) (CLI) or [**Fork Conversation**](https://antigravity.google/docs/fork) (App) | Clones the conversation up to that point into a separate session. |
| Switch to a completely unrelated task | `/clear` / `/new` (CLI) or **New Conversation** (App) | Starts a fresh conversation with an empty history. |

## Notes

- Available on: Antigravity App (`v2.21.0+`), Antigravity CLI (`v1.2.15+`).
- Antigravity compacts automatically near the context limit; `/compact` triggers the same step on demand. Compaction calls no tools and modifies no files. Only a leading `/compact` triggers it (not inside other text or attachments). Bare `/compact` writes the checkpoint and stops; text after it guides summarization and is then answered with the compacted context.
- Preserved: a structured continuation summary (task and success criteria, progress, findings and decisions, errors and fixes, active context, next steps, standing rules), deterministic snapshots (recent user requests and attached images/PDFs/files, active background tasks, live subagents, session artifacts), and your workspace files and loaded rules, skills, tools, and MCP servers. Earlier messages remain in scrollback and saved history; only what is sent in future requests is shortened.
- App: status shows **Compacting**; click **Stop** to cancel (no checkpoint written). CLI: shows `Compacting conversation… (<elapsed> · esc to cancel)`; Esc / Ctrl + C cancels and prints `Compaction cancelled. Conversation was not compacted.`; the post-compaction estimate includes the summary plus non-shrinkable overhead (system instructions, tool definitions, loaded customizations) and matches `/context`. Bare `/compact` before any response prints `Nothing to compact yet.`; `/compact <message>` before any response sends the message normally.
- Headless `/compact` works when resuming a conversation unless `--disable-slash-commands` (or `"disableSlashCommands": true`) is set.
- Different from `agy conversations compact` (offline database shrinking); see conversations-subcommand.md.
- Source: https://antigravity.google/docs/commands/compact (retrieved 2026-12-07)

## Related

- [command-btw.md](./command-btw.md)
- [conversations.md](./conversations.md)
- [conversations-subcommand.md](./conversations-subcommand.md)
