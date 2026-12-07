---
source: https://docs.grok.com/build/agents-window/agent/agent-review
---

# Agent review

Agent Review runs a dedicated code review on your local changes from inside Grok Build.

## Signature / Usage

```text
/agent-review
```

Setup: open **Settings**, go to **Source Control**, find **Agent Review** and configure your preferences.

## Options / Props

### Ways to start a review

| Trigger | Description |
| --- | --- |
| Automatic | When enabled in settings, Agent Review runs after every commit is made. |
| Slash command | Type `/agent-review` in the agent window input to trigger a review on demand. |
| Source Control tab | Run Agent Review to compare all local changes against your main branch. This catches issues across your full set of changes, not only the latest edit. |

### Review depth

| Depth | Speed | Cost | Best for |
| --- | --- | --- | --- |
| Quick | Fast | Low | Small diffs, formatting changes, or a fast sanity check |
| Deep | Slow | High | Complex logic, security-sensitive code, or large refactors |

## Notes

- Agent Review also reads repository rules from `BUGBOT.md` files. To set up these rule files, see the BugBot docs (https://docs.grok.com/build/agents-window/bugbot).
- You can set it to run automatically after every agent task, or leave it manual and trigger it yourself.
- Distinct from Claude Code, OpenAI Codex, and OpenCode review features; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/agent-review (retrieved 2026-12-07)
- See also: Rules (https://docs.grok.com/build/agents-window/rules)

## Related

- [Agent overview](./agent-overview.md)
