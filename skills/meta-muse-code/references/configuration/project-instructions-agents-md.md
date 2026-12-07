---
source: https://dev.meta.ai/docs/muse-code/configuration
---

# Project instructions with AGENTS.md

`muse init` seeds your project's agent rules. It writes a single `AGENTS.md` into the current directory. It creates no other files, and does **not** change `settings.json`.

## Signature / Usage

```bash
muse init            # write AGENTS.md in the current directory
muse init --dry-run  # show what it would write, change nothing
```

## Notes

- Without `--force`, `muse init` stops if `AGENTS.md` already exists. With `--force`, it overwrites the file completely, so save any existing content first.
- **How Muse Code loads instruction files.** From your workspace root, Muse Code walks up to the nearest `.git` boundary. At each directory level, it checks `AGENTS.md`, `CLAUDE.md`, `.agents/AGENTS.md`, then `.claude/CLAUDE.md`; the first existing file in that order wins for that level.
- Precedence when guidance conflicts: project rules win over user rules; among project files, the deeper file wins over a shallower one.
- Your machine-wide user rules always load. Project rules load only after you trust the workspace (see [Trust scopes](./trust-scopes.md)). On an untrusted checkout, Muse Code ignores project `AGENTS.md` and `CLAUDE.md` until you trust it.
- Conservative by default: Muse Code won't commit, amend, or push your work unless you ask it to in the session, it keeps scratch files outside your checkout, and it reverts incidental edits it didn't need. The end of a task is not a request to commit.
- Muse Code reads `CLAUDE.md` as an instruction file, but it is a separate product from Claude Code (anthropic-claude-code* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-07)

## Related

- [Trust scopes](./trust-scopes.md)
- [Local memory](./local-memory.md)
