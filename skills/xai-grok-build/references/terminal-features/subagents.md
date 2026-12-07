---
source: https://docs.grok.com/build/features/subagents
---

# Terminal UI subagents

Subagents are independent child sessions with their own context. They return a summary to the parent when finished. Enabled by default when the setting is unset. This page covers the Terminal UI; the Agents Window has its own subagents page.

## Signature / Usage

Add or override types under `.grok/agents/` or `~/.grok/agents/`. Manage agents and personas with `/config-agents` (alias `/agents`) or `/personas`. Define personas under `[subagents.personas]` or `.grok/personas/*.toml` / `~/.grok/personas/*.toml`.

```text
.grok/agents/
~/.grok/agents/
/config-agents
/personas
[subagents.personas]
```

## Options / Props

Built-in types:

| Type | Role |
| ---- | ---- |
| `general-purpose` | Default full-capability child |
| `explore` | Read, list, and search only (no shell, no edits) |
| `plan` | Drafts an implementation plan (no shell, no edits) |

## Notes

- Personas are behavioral overlays only (tone, focus, contracts).
- Grok Build subagents are a separate product feature from Claude Code subagents (anthropic-claude-code-extend skill), OpenAI Codex subagents (openai-codex skill), and OpenCode agents (opencode-usage skill).
- Source: https://docs.grok.com/build/features/subagents (retrieved 2026-12-07)

## Related

- [Agent messaging](./agent-messaging.md)
- [Workflows](./workflows.md)
- [Plan mode](./plan-mode.md)
