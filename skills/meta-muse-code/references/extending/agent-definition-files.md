---
source: https://dev.meta.ai/docs/muse-code/agents
---

# Keep agent definitions in files

Save a definition you reuse as a Markdown file. The YAML frontmatter holds `name`, `description` and the optional fields, and the body is the prompt.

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

## Options / Props

| Location | Description |
| --- | --- |
| Project: `.agents/agents/` | In the directory where you start Muse Code. Commit them to share the agents with your team. Project definitions load only after you trust the workspace. |
| User: `~/.config/muse/agents/` | Or `$XDG_CONFIG_HOME/muse/agents/` when `XDG_CONFIG_HOME` is set; available in every project. |

## Notes

- Muse Code loads the definitions from these folders and from `--agents` together. When two sources define the same name, the first of these wins: definitions your organization manages, `--agents`, project files, user files, plugins, and the built-in agents.
- A managed definition can't be replaced: if your organization manages a `general-purpose` definition, the one you pass with `--agents` has no effect.
- Recipes that run Muse Code with an `--agents` definition file (Meta Model Cookbook): [Port Python to Rust with Muse Wonder and Muse Ember](https://dev.meta.ai/docs/cookbook/python-to-rust) (a Muse Wonder planner dispatches Muse Ember port-workers defined in `agents/agents.json`, porting 16 lexers in parallel; the file also gives `general-purpose` the worker's definition) and [Organize a photo library with parallel subagents](https://dev.meta.ai/docs/cookbook/organize-photos-with-subagents) (a Muse Wonder lead writes a photo pipeline and 16 Muse Ember workers run it; the recipe also replaces `general-purpose`).
- Next steps listed by the source: [subagents and multi-agent](./subagents.md), [workflows](https://dev.meta.ai/docs/muse-code/workflows), and the [permissions and sandbox boundary](https://dev.meta.ai/docs/muse-code/permissions).
- These are Muse Code agent files, separate from Claude Code subagent files (anthropic-claude-code-extend), OpenAI Codex agents (openai-codex) and OpenCode agents (opencode-usage), even though the layout looks similar.
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-07)

## Related

- [agent-definitions.md](./agent-definitions.md)
- [replace-default-subagent.md](./replace-default-subagent.md)
