---
source: https://dev.meta.ai/docs/muse-code/extending#skills
---

# Skills

A skill packages a repeatable workflow the agent can load on demand: a set of instructions, and optionally tools and files, that turn "explain how we do X" into a single invocation. Muse Code ships built-in skills, and you can add your own or import them from other agents.

## Signature / Usage

```bash
muse skills list                    # every skill, all sources
muse skills inspect <skill-id>
muse skills enable <skill-id> --scope project
muse skills install ./my-skill --scope user
muse skills validate ./my-skill     # check it before installing
muse skills import --from claude    # or: --from codex
```

## Options / Props

Skills load from four sources:

| Source | Location |
| --- | --- |
| Built-in | Skills that ship with Muse Code. |
| User | Account-wide skills in `$XDG_CONFIG_HOME/muse/skills` and `~/.agents/skills`, available in every project. Muse Code also discovers `~/.claude/skills` and `$CODEX_HOME/skills` by default, falling back to `~/.codex/skills` when `CODEX_HOME` is unset. A user preference and rollout gate can disable these foreign personal skill roots. |
| Project | Skills committed to a repo under `<repo>/.agents/skills/<skill-id>/SKILL.md`, shared with anyone who clones it. Muse Code also scans repo-local `.codex/skills` and `.claude/skills`. |
| Plugin | Skills contributed by enabled plugin bundles. |

## Notes

- In an interactive session, invoke a skill with its slash shortcut. Built-in skills include `/plan` (turn a task into a grounded, decision-complete plan, then stop for approval), `/grill` (stress-test a plan or design before you build, recording each settled decision and a written scope contract in your project docs), `/taste` (a design-quality gate for frontend work), and `/threejs` (references for building Three.js scenes).
- Changelog 1.5.0 also adds a `gamedev` skill for everyone: build, port and debug games and 3D graphics, with a process that plays the build before it ships.
- The agent can also load a relevant skill when a background observer (skill recall, see [subagents.md](./subagents.md)) surfaces one.
- The bundled `migrate` skill imports your Claude Code or Codex memory notes and MCP servers into Muse Code. Invoke it with `/migrate`. It complements `muse skills import`, which brings in skills from those agents.
- Muse Code skills are a separate product feature from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex) and OpenCode skills (opencode-usage), even though it also scans `.claude/skills`, `.codex/skills` and `.agents/skills`.
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [subagents.md](./subagents.md)
- [hooks.md](./hooks.md)
- [mcp-servers.md](./mcp-servers.md)
