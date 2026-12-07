---
source: https://geminicli.com/docs/tools/memory
---

# Memory files

Gemini CLI persists durable facts, user preferences, and project details by editing Markdown memory files directly.

## Signature / Usage

Memory locations the agent routes to:

```text
~/.gemini/GEMINI.md
```

The agent routes memories to the appropriate Markdown file: shared project instructions go in repository `GEMINI.md` files, private project notes go in the per-project private memory folder, and cross-project personal preferences go in the global `~/.gemini/GEMINI.md` file.

## Notes

- **Storage:** Edits Markdown files with `write_file` or `replace`.
- **Loading:** The stored facts are automatically included in the hierarchical context system for all future sessions.
- **Format:** Keeps durable instructions concise and avoids duplicating the same fact across multiple memory tiers.
- Use cases: persisting user preferences (for example, "I prefer functional programming"); saving project-wide architectural decisions; storing frequently used aliases or system configurations.
- See the Memory management guide and the Project context (GEMINI.md) documentation for how this information is loaded.
- Gemini CLI memory (`GEMINI.md`) is distinct from Claude Code (anthropic-claude-code-* skills) CLAUDE.md memory, OpenAI Codex (openai-codex) AGENTS.md and OpenCode (opencode-usage) instructions.
- Source: https://geminicli.com/docs/tools/memory (v0.72.1, retrieved 2026-12-07)

## Related

- [memory-import.md](./memory-import.md)
- [file-system-tools.md](./file-system-tools.md)
- [slash-commands-management.md](./slash-commands-management.md)
