---
source: https://antigravity.google/docs/migration/cursor
---

# Cursor .mdc rules to Antigravity rules

Each `.cursor/rules/<name>.mdc` file is converted into `rules/<name>.md` with its trigger frontmatter mapped to an Antigravity rule trigger.

## Signature / Usage

Before:

```markdown
---
description: TypeScript API route conventions
globs:
  - src/api/**/*.{ts,tsx}
alwaysApply: false
---

Always validate request payloads with Zod before calling service handlers.
```

After:

```markdown
---
trigger: glob
globs: "**/src/api/**/*.ts, **/src/api/**/*.tsx"
description: TypeScript API route conventions
---

Always validate request payloads with Zod before calling service handlers.
```

## Options / Props

| Cursor `.mdc` frontmatter | Antigravity rule trigger | Notes |
| --- | --- | --- |
| `alwaysApply: true` | `trigger: always_on` | Loaded in every conversation |
| Non-empty `globs` | `trigger: glob` | YAML lists are flattened into a comma-separated string, brace globs (`**/*.{ts,tsx}`) are expanded, and relative paths are prefixed with `**/` |
| Non-empty `description` (no `globs`) | `trigger: model_decision` | Loaded automatically when relevant to the task |
| Neither `alwaysApply`, `globs`, nor `description` | `trigger: manual` | Invoked only when explicitly referenced |

## Notes

- Source: https://antigravity.google/docs/migration/cursor (retrieved 2026-12-07)
- Each Antigravity rule file has a 24 KB cap; larger `.mdc` files are flagged so you can split them.

## Related

- [import-from-cursor.md](./import-from-cursor.md)
