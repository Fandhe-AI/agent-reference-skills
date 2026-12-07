---
source: https://dev.meta.ai/docs/muse-code/extending#skills
---

# Manage skills

List, validate, install and import Agent Skills with `muse skills`.

## Signature / Usage

```bash
muse skills list                    # every skill, all sources
muse skills inspect <skill-id>
muse skills enable <skill-id> --scope project
muse skills install ./my-skill --scope user
muse skills validate ./my-skill     # check it before installing
muse skills import --from claude    # or: --from codex
```

## Notes

- Sources: built-in, user (`$XDG_CONFIG_HOME/muse/skills`, `~/.agents/skills`), project (`<repo>/.agents/skills/<skill-id>/SKILL.md`) and plugin. Foreign roots such as `~/.claude/skills` are also discovered by default.
- Built-in slash skills include `/plan`, `/grill`, `/taste` and `/threejs`; `/migrate` imports Claude Code or Codex memory notes and MCP servers, while `muse skills import` imports skills.
- These are Muse Code's skills, discovered alongside but managed separately from Claude Code skills (anthropic-claude-code-extend), Codex skills (openai-codex) and OpenCode skills (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-07)

## Related

- [Skills](../references/extending/skills.md)
