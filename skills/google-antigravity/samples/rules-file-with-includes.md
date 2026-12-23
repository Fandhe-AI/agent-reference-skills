---
source: https://antigravity.google/docs/rules
---

# Rules with Frontmatter and File Includes

Write persistent rules under `.agents/rules/`, pull in shared files with `@[label](path)`, and share rule sets with `.agents/rules.json`.

## Signature / Usage

Frontmatter keys for a rule in `.agents/rules/*.md`:

```yaml
---
trigger: model_decision       # Required: always_on | model_decision | glob | manual
description: "..."            # Required for model_decision; recommended for all rules
globs: "*.ts, *.tsx"          # Required for glob (singular `glob:` is also accepted)
---
```

File includes inside any rule file:

```markdown
Follow our shared API design standards:
@[API Design Standards](../docs/api-standards.md)

When updating database models, check @src/db/schema.ts first.
```

Share rules across projects with `.agents/rules.json`:

```json
{
  "inherits": [
    { "path": "../shared-config/.agents/rules.json" }
  ],
  "entries": [
    {
      "path": "../shared-rules",
      "exclude": ["deprecated_rules.md", "draft_rules.md"]
    },
    {
      "path": ".agents/rules",
      "include_only": ["frontend/react.md"]
    }
  ]
}
```

## Notes

- `AGENTS.md` and `GEMINI.md` need no frontmatter (an optional leading block can supply a `description`) and are always active; every `.md` inside `rules/` must start with frontmatter and a valid `trigger`, or the rule is silently discarded.
- `@[label](path)` inlines the file contents; `@filename` only rewrites to an absolute workspace path.
- Limits: 24,000 bytes per rule file and a 20,000-token aggregate budget for always-on rules.
- Only immediate `.md` children of `.agents/rules/` are scanned; nested files need an `.agents/rules.json` entry.
- These are Antigravity rules, distinct from Claude Code `CLAUDE.md` / rules, OpenAI Codex rules, and OpenCode instructions (see the anthropic-claude-code, openai-codex, and opencode-usage skills).
- Source: https://antigravity.google/docs/rules (retrieved 2026-12-23)

## Related

- [Rules](../references/customize/rules.md)
- [Rule includes and limits](../references/customize/rule-includes-and-limits.md)
