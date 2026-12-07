---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Track background tasks

When the agent runs work in the background, such as long shell commands or monitors, you manage it through the Tasks surface.

## Signature / Usage

```
/tasks      # open the Tasks drawer
/subagents  # view running and past subagents
/stop       # stop applicable background work
```

## Options / Props

| Command | Description |
| --- | --- |
| `/tasks` | Opens a drawer for background tasks and direct subagents, with controls for the selected row |
| `/subagents` | Opens the subagent view for running and completed descendants |
| `/stop` | Cancels applicable background tasks and terminals |

## Notes

- `/stop` does not blanket-cancel direct subagents; manage those through `/tasks`. This is different from `Esc`, which only ends the current turn.
- Muse Code subagents are distinct from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex subagents (openai-codex) and OpenCode agents (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-07)

## Related

- [slash-commands.md](./slash-commands.md)
- [workflows-run.md](./workflows-run.md)
