---
source: https://geminicli.com/docs/cli/skills-best-practices
---

# Agent Skill best practices

Design principles for high-quality, reliable Agent Skills.

## Signature / Usage

```text
my-skill/
├── SKILL.md       (Required) Core instructions and metadata
├── scripts/       (Optional) Executable logic (Node.js, Python, etc.)
├── references/    (Optional) Documentation to be loaded as needed
└── assets/        (Optional) Templates and non-executable resources
```

## Options / Props

| Topic | Guidance |
| --- | --- |
| Design for discovery | The `description` is the only information the model has before activation. Be specific (keywords like "audit," "security," "refactor," "migration"); define the trigger (e.g., "Use this skill when the user asks to review a PR for performance regressions"); avoid overlap with other skills and general model capabilities. |
| Progressive disclosure | Three levels: (1) Metadata (name + description) always in context (~100 words); (2) `SKILL.md` body loaded only after the skill triggers (<5k words); (3) bundled resources loaded only as needed. |
| High freedom | Text-based instructions; when multiple approaches are valid or decisions depend on context. |
| Medium freedom | Pseudocode or scripts with parameters; when a preferred pattern exists but some variation is acceptable. |
| Low freedom | Specific scripts, few parameters; when operations are fragile and error-prone, or a specific sequence MUST be followed. |

## Notes

- Keep the `SKILL.md` body focused on core procedural instructions; move detailed reference material, schemas, and examples into separate files in `references/`.
- Bundle resources: use scripts for deterministic tasks (e.g., running a linter, fetching data from an API) in `scripts/`; agentic ergonomics: ensure scripts output LLM-friendly stdout, suppress verbose tracebacks, give clear, concise success/failure messages; put common file headers or boilerplate in `assets/`.
- Security and privacy: avoid hardcoded secrets in scripts or documentation; inspect the `SKILL.md` and scripts of any skill from an untrusted source before installing; design skills to be as focused as possible to limit the impact of errors.
- Gemini CLI's Agent Skills are a separate implementation from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), OpenCode skills (opencode-usage), and Google Antigravity skills.
- Source: https://geminicli.com/docs/cli/skills-best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [creating-agent-skills.md](./creating-agent-skills.md)
- [agent-skills-overview.md](./agent-skills-overview.md)
