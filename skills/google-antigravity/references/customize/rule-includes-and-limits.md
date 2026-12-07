---
source: https://antigravity.google/docs/rules#size-limits-and-token-budgets
---

# Rule file includes, rules.json sharing, and size limits

How rules reference other files, share rules across projects, and stay within size and token budgets.

## Signature / Usage

```markdown
Follow our shared API design standards:
@[API Design Standards](../docs/api-standards.md)

When updating database models, check @src/db/schema.ts first.
```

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

## Options / Props

| Limit | Value |
| --- | --- |
| Per-file limit | 24 KB (`24,000` bytes); Antigravity truncates any single rule file that exceeds 24,000 bytes (after expanding `@[label](https://antigravity.google/docs)` includes). |
| Aggregate rules budget | 20,000 tokens, shared by all active global and `always_on` rules, separate from the customization budget (plugins such as skills and MCP). If exceeded, Antigravity demotes the largest rule files from inline text to lightweight pointers (`- <path>: <description>`), allowing the agent to read them on demand. |

| Include syntax | Behavior |
| --- | --- |
| `@[label](https://antigravity.google/docs)` | Inlines the target file's contents into the rule before prompt evaluation and size-limit checks. Relative paths resolve from the directory containing the rule file; paths starting with `~/` expand to your home directory. If the included file has YAML frontmatter, only the Markdown body is spliced in. |
| `@filename` | Does not inline contents. Resolves the path (relative to the rule file, or workspace-relative/absolute) and rewrites it to a canonical absolute workspace path (`@/workspace/path`) so the agent has an unambiguous file reference. |

## Notes

- Includes work inside any rule file (`AGENTS.md`, `GEMINI.md`, or `.agents/rules/*.md`).
- Use `.agents/rules.json` to share rules stored outside `.agents/rules/` or to include nested subdirectories while preserving their YAML frontmatter and triggers.
- Antigravity's rules and includes are distinct from `CLAUDE.md` imports in Claude Code (anthropic-claude-code* skills) and from OpenAI Codex (openai-codex) or OpenCode (opencode-usage) instruction handling.
- Source: https://antigravity.google/docs/rules (retrieved 2026-12-07)

## Related

- [rules.md](./rules.md)
- [discovery-manifests.md](./discovery-manifests.md)
