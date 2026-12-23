---
source: https://antigravity.google/docs/skills
---

# Agent Skill (SKILL.md) Creation

Create a skill folder with a `SKILL.md` manifest and manage skill bundles from the CLI.

## Signature / Usage

Skill folder layout:

```text
my-skill/
├── SKILL.md       # Required skill instructions and metadata
├── references/    # Optional detailed docs loaded on demand
├── scripts/       # Optional executable scripts
├── examples/      # Optional reference implementations
└── resources/     # Optional templates, schemas, or data files
```

Manifest (`SKILL.md`):

```yaml
---
name: code-review
description: Reviews code changes for bugs, style issues, and best practices. Use when reviewing pull requests or checking code quality.
---

# Code Review Skill

When reviewing code, follow these steps:

## Review checklist

1. **Correctness**: Verify that the code satisfies specifications.
2. **Edge cases**: Ensure error conditions and boundaries are handled.
3. **Style**: Follow project naming and architectural patterns.
4. **Performance**: Identify potential bottlenecks or inefficiencies.
```

Manage skill bundles with `agy plugin`:

```bash
# List installed plugins (pass --json to include bundled skill names and paths)
agy plugin list
agy plugin list --json

# Install a plugin from the official marketplace (defaults to @antigravity-plugins-official)
agy plugin install <plugin-name>

# Install a skill bundle from a GitHub URL or local plugin path
agy plugin install https://github.com/<owner>/<repo>
agy plugin install ./my-skills-plugin
```

## Notes

- Workspace skills live in `<workspace-root>/.agents/skills/<skill-folder>/` (legacy `.agent/skills` is still read); global skills live in `~/.gemini/config/skills/<skill-folder>/`, which wins over the cross-tool location `~/.agents/skills/<skill-folder>/` in the App and CLI.
- The `.agents/skills/` path is the same directory that Codex and OpenCode read for skills installed with `npx skills add`; keep that in mind when installing skills with `npx skills add` into a project that also uses Antigravity.
- `description` is required and is what the agent sees when deciding whether to apply the skill; `name` defaults to the folder name.
- The CLI converts each skill into a slash command (`/<skill-name>`) unless its frontmatter sets `disable-slash-command: true`; run `/skills reload` after adding one while the CLI is running.
- These are Antigravity Agent Skills (open standard, `SKILL.md`), distinct from Claude Code, Codex, and OpenCode skills in their own discovery paths (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).
- Source: https://antigravity.google/docs/skills (retrieved 2026-12-23)

## Related

- [Agent skills](../references/customize/agent-skills.md)
- [Skill locations](../references/customize/skill-locations.md)
