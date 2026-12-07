---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Clarifying questions and /plan

When the agent needs a decision it can't infer from the workspace, it pauses the turn and shows a short set of clarifying questions.

## Signature / Usage

```
/plan
```

Invoke the built-in `/plan` skill to have the agent produce a plan and stop for your approval before it builds.

## Options / Props

| Key | Action |
| --- | --- |
| Number keys | Pick an option |
| `Space` | Toggles a multi-select option |
| `Tab` | Adds an optional free-text note |
| `←/→` | Moves between questions |
| `Enter` | Submits after a review step |
| `Esc` | Interrupts instead of an answer |

## Notes

- The agent shows one to three questions, each with a few options, single- or multi-select.
- Your answers are conversational input that steer the next steps. They don't grant the agent any filesystem, shell, network, or approval authority.
- The agent asks only when the answer changes what it does next. It won't stop to ask about things it can verify itself, or about conventional defaults.
- Muse Code's `/plan` skill is distinct from Claude Code plan mode and Agent Skills (anthropic-claude-code-extend) and from OpenAI Codex / OpenCode features.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-07)

## Related

- [slash-commands.md](./slash-commands.md)
