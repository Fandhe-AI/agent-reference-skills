---
source: https://geminicli.com/docs/tools/memory
---

# Memory files

Gemini CLI persists durable facts, user preferences, and project details by editing Markdown memory files directly.

## Signature / Usage

Tell the agent to remember a fact. Snippet taken from https://geminicli.com/docs/cli/tutorials/memory-management (the "Saving a memory" prompts; the agent edits the appropriate memory Markdown file so the fact is loaded in future sessions):

```text
Remember that I prefer using 'const' over 'let' wherever possible.
```

```text
Save the fact that the staging server IP is 10.0.0.5.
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
- Source: https://geminicli.com/docs/cli/tutorials/memory-management (v0.72.1, retrieved 2026-12-07)

## Related

- [memory-import.md](./memory-import.md)
- [file-system-tools.md](./file-system-tools.md)
- [slash-commands-management.md](./slash-commands-management.md)
