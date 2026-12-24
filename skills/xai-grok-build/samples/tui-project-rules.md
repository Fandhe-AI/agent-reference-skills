---
source: https://docs.grok.com/build/features/project-rules
---

# Terminal UI project rules (AGENTS.md)

Give Grok per-directory conventions with `AGENTS.md`, add per-session rules, and verify what was loaded.

## Signature / Usage

A nested `AGENTS.md` scopes to its subtree:

```text
my-monorepo/
  AGENTS.md                # repo-wide rules
  packages/
    frontend/AGENTS.md     # "Use React. Prefer CSS modules."
    backend/AGENTS.md      # "Use Express. Follow REST conventions."
```

Add rules for a single run:

```bash
grok --rules "Always use TypeScript. Prefer functional components."
```

List the rules files Grok found:

```bash
grok inspect
```

## Notes

- Load order: global rules in `~/.grok/`, then every directory from the repo root down to the working directory; deeper files win on conflicts.
- Within each directory Grok reads `AGENTS.md`, `Agents.md`, `AGENT.md`, `CLAUDE.md`, `Claude.md`, `CLAUDE.local.md`, plus every `*.md` in `.grok/rules/`. Files ignored by `.gitignore` are skipped.
- The Terminal UI also loads `.mdc` rules sitting directly in `.cursor/rules/` (not in subfolders): `alwaysApply: true` in full, `globs` or `description` as a pointer to the file.
- `--system-prompt-override` replaces the system prompt entirely; `--rules` appends.
- Grok Build rules are separate from Claude Code memory, OpenAI Codex `AGENTS.md` handling, and OpenCode instructions, although it also reads `CLAUDE.md` for compatibility.
- Source: https://docs.grok.com/build/features/project-rules (retrieved 2026-12-24)

## Related

- [Terminal UI headless scripting](./tui-headless-scripting.md)
- [project-rules reference](../references/terminal-features/project-rules.md)
- [rules reference (Agents Window)](../references/agents-window/rules.md)
