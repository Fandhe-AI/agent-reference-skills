---
source: https://geminicli.com/docs/tools/activate-skill
---

# activate_skill tool

The `activate_skill` tool lets Gemini CLI load specialized procedural expertise and resources when they are relevant to your request.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/cli/creating-skills

```bash
/skills
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `name` | enum (required) | The name of the skill to activate (for example, `code-reviewer`, `pr-creator`, or `docs-writer`). |

## Notes

- The tool is used exclusively by the Gemini agent. You cannot invoke it manually.
- When the agent identifies that a task matches a discovered skill, it requests to activate it. Once activated, the agent's behavior is guided by the skill's instructions until the task is complete.
- Behavior: skills contain expert-level procedures for complex workflows; activating a skill can grant the agent access to new, task-specific tools; skills help the agent focus on the most relevant standards and conventions.
- This is a Gemini CLI built-in tool and a different mechanism from Claude Code's Skill tool (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), and OpenCode skills (opencode-usage).
- Source: https://geminicli.com/docs/tools/activate-skill (v0.72.1, retrieved 2026-12-07)

## Related

- [agent-skills-overview.md](./agent-skills-overview.md)
- [creating-agent-skills.md](./creating-agent-skills.md)
