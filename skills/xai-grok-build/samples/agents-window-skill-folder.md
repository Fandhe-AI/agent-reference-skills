---
source: https://docs.grok.com/build/agents-window/skills
---

# Agents Window skill folder and SKILL.md

Create an Agent Skills folder with a `SKILL.md` file for the Agents Window.

## Signature / Usage

Each skill is a folder containing a `SKILL.md` file:

```text
.agents/
└── skills/
    └── my-skill/
        └── SKILL.md
```

Skills can include optional directories for scripts, references, and assets:

```text
.agents/
└── skills/
    └── deploy-app/
        ├── SKILL.md
        ├── scripts/
        │   ├── deploy.sh
        │   └── validate.py
        ├── references/
        │   └── REFERENCE.md
        └── assets/
            └── config-template.json
```

`SKILL.md` starts with YAML frontmatter:

```text
---
name: my-skill
description: Short description of what this skill does and when to use it.
---

# My Skill

Detailed instructions for the agent.

## When to Use

- Use this skill when...
- This skill is helpful for...

## Instructions

- Step-by-step guidance for the agent
- Domain-specific conventions
- Best practices and patterns
- Use the ask questions tool if you need to clarify requirements with the user
```

## Notes

- Grok Build also loads skills from `.claude/skills/`, `.codex/skills/`, `~/.claude/skills/`, and `~/.codex/skills/` for compatibility.
- Skill directories may be nested; Grok Build walks the skills root recursively, and a skill's identity is the folder containing `SKILL.md`.
- The Terminal UI discovers skills from `.grok/skills/` and `~/.grok/skills/` (see the Terminal UI skills reference).
- These are Grok Build skills, distinct from Claude Code Agent Skills, OpenAI Codex skills, and OpenCode skills, even though the `SKILL.md` layout is similar.
- Source: https://docs.grok.com/build/agents-window/skills (retrieved 2026-12-07)

## Related

- [Agents Window custom subagent](./agents-window-custom-subagent.md)
- [skills reference (Agents Window)](../references/agents-window/skills.md)
- [skills reference (Terminal UI)](../references/terminal-features/skills.md)
