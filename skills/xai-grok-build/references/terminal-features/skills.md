---
source: https://docs.grok.com/build/features/skills-plugins-marketplaces
---

# Agent Skills (SKILL.md)

Skills are reusable folders containing markdown instructions, script files, and resources for agents. This page covers the Terminal UI; the Agents Window has its own skills page.

## Signature / Usage

Grok discovers skills from:

```text
./.grok/skills/
~/.grok/skills/
~/.agents/skills/
```

Also from any enabled plugin's `skills/` directory, and extra paths under `[skills] paths` in `~/.grok/config.toml`. `./.grok/skills/` is walked up to the repo root. User-invocable skills also appear as slash commands, for example `/<skill-name>`.

`SKILL.md` starts with YAML frontmatter. Extra keys are ignored.

## Options / Props

| Field | Description |
| ----- | ----------- |
| `name` | Identifier. Directory name if omitted. |
| `description` | What it does and when to use it. First body paragraph if omitted. |
| `when-to-use` | Extra trigger phrases. Alias: `when_to_use`. |
| `paths` | Gitignore globs. Hidden until a matching file is touched. |
| `allowed-tools` | Does not grant or restrict tools. Accepts a YAML list or a comma/space-separated string. |
| `argument-hint` | Slash-command autocomplete hint. |
| `user-invocable` | Show as a slash command. Default `true`. `false` hides it from you and from the model. Only the literal `true` counts; `yes` is false. |
| `disable-model-invocation` | Slash command only; no automatic invoke. Default `false`. |
| `metadata` | String map. `author` and `short-description` are shown in the UI. |

## Notes

- Grok accepts `model`, `effort`, `license`, and `compatibility` and does not apply them.
- Claude Code compatibility: Grok automatically reads Claude Code marketplaces, plugins, skills, MCPs, agents, hooks, and instruction files (`CLAUDE.md`, `Claude.md`, `CLAUDE.local.md`, and `.claude/rules/`) alongside `.grok/`. No extra setup is needed.
- Agents.md compatibility: Grok also discovers user-level skills and commands from `~/.agents/skills/` and `~/.agents/commands/`.
- Subagents spawn independent child sessions that handle tasks in parallel; see the Subagents page.
- Grok Build skills are a separate product feature from Claude Code Agent Skills (anthropic-claude-code-extend skill), OpenAI Codex skills (openai-codex skill), and OpenCode skills (opencode-usage skill), although Grok reads Claude Code skill folders for compatibility. `~/.agents/skills/` is also the install path used by this repository's distributed skills for Codex/OpenCode.
- Source: https://docs.grok.com/build/features/skills-plugins-marketplaces (retrieved 2026-12-07)

## Related

- [Plugins and marketplaces](./plugins-marketplaces.md)
- [Hooks](./hooks.md)
- [Subagents](./subagents.md)
