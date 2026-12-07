---
source: https://dev.meta.ai/docs/muse-code/agents#keep-definitions-in-files
---

# Agent definition as a Markdown file

Keep a reusable agent definition as a Markdown file with YAML frontmatter.

## Signature / Usage

```markdown
---
name: subagent
description: Executes one well-defined coding part of a larger plan, such as implementing a module, adding tests or fixing a bug.
model: muse-ember-1.0
effort: medium
---

You receive one part of a larger plan from the lead. Complete that part as the task
describes, creating or changing the files it needs. Run the checks the task names.
Reply with what you changed and whether the checks pass.
```

## Notes

- Frontmatter holds `name`, `description` and the optional fields; the body is the prompt.
- Project definitions live in `.agents/agents/` where Muse Code starts and load only after the workspace is trusted. User definitions live in `~/.config/muse/agents/` (or `$XDG_CONFIG_HOME/muse/agents/`).
- Files and `--agents` load together; on a name collision the precedence is managed, `--agents`, project, user, plugins, built-ins.
- The `.agents/` directory is read-only inside the sandbox, so the agent cannot rewrite its own definitions. This is separate from Claude Code `.claude/agents` (anthropic-claude-code-extend).
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-07)

## Related

- [Agent definition files](../references/extending/agent-definition-files.md)
- [Custom agents with --agents](./custom-agents-json.md)
