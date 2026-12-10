---
source: https://docs.grok.com/build/features/project-rules
---

# AGENTS.md (project rules)

Project rules are Markdown files that Grok loads into context for every session in a directory tree. Put coding conventions, build and test commands, and architecture notes in an `AGENTS.md` at your repo root. This page covers the Terminal UI; the Agents Window has its own rules page.

## Signature / Usage

A nested `AGENTS.md` scopes to its subtree, so a monorepo can carry different conventions per package:

```text
my-monorepo/
  AGENTS.md                # repo-wide rules
  packages/
    frontend/AGENTS.md     # "Use React. Prefer CSS modules."
    backend/AGENTS.md      # "Use Express. Follow REST conventions."
```

Add rules for a single run without editing files:

```bash
grok --rules "Always use TypeScript. Prefer functional components."
```

Verify what was loaded:

```bash
grok inspect
```

## Options / Props

| Flag | Effect |
| --- | --- |
| `--rules` | Grok appends the text to the system prompt |
| `--system-prompt-override` | Replaces the system prompt entirely |

## Notes

- Discovery order, with deeper files taking precedence on conflicts: (1) global rules in `~/.grok/`; (2) every directory from the repo root down to the working directory (or only the working directory outside a git repo).
- Within each directory, Grok reads any of `AGENTS.md`, `Agents.md`, `AGENT.md`, `CLAUDE.md`, `Claude.md`, and `CLAUDE.local.md`, plus every `*.md` file in a `.grok/rules/` directory. Files ignored by `.gitignore` are skipped, which keeps personal overrides like `CLAUDE.local.md` out of shared context.
- `.claude/rules/` and `.cursor/rules/` are read for compatibility: Grok loads only plain `*.md` files sitting directly in those directories and does not load `.mdc` files at all. Project rules written for the Grok Build desktop app use `.mdc`, so that rule set produces no rules here; copy them into `.grok/rules/` as `*.md`, or move the content into an `AGENTS.md`. Every rule loaded from these directories is loaded in every session: frontmatter such as `globs` or `alwaysApply` is stripped rather than applied, and nested subdirectories are not searched.
- Files are loaded in full, with no size cap; short, specific instructions are followed more reliably than long ones.
- `grok inspect` lists each rules file Grok found, with its path and approximate token count.
- Grok Build's rules loading is a separate product feature from Claude Code memory / CLAUDE.md handling (anthropic-claude-code skill), OpenAI Codex AGENTS.md (openai-codex skill), and OpenCode instructions (opencode-usage skill), although Grok reads `CLAUDE.md` and `AGENTS.md` for compatibility.
- Source: https://docs.grok.com/build/features/project-rules (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Skills](./skills.md)
- [Sessions](./sessions.md)
