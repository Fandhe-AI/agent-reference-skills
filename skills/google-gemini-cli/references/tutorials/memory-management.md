---
source: https://geminicli.com/docs/cli/tutorials/memory-management
---

# Manage context and memory

Define project-wide rules with `GEMINI.md`, teach the agent persistent facts in chat, and inspect or reload the active context.

## Signature / Usage

Create `GEMINI.md` in the project root:

```markdown
# Project Instructions

- **Framework:** We use React with Vite.
- **Styling:** Use Tailwind CSS for all styling. Do not write custom CSS.
- **Testing:** All new components must include a Vitest unit test.
- **Tone:** Be concise. Don't explain basic React concepts.
```

Save a memory in chat:

```text
Remember that I prefer using 'const' over 'let' wherever possible.
```

```text
Save the fact that the staging server IP is 10.0.0.5.
```

Inspect the full loaded context:

```text
/memory show
```

Reload after editing a `GEMINI.md` during a session:

```text
/memory reload
```

## Options / Props

### Context hierarchy

| Scope | Path | Applies to |
|-------|------|------------|
| Global | `~/.gemini/GEMINI.md` | Every project |
| Project Root | `./GEMINI.md` | The current repository |
| Subdirectory | `./src/GEMINI.md` | The `src` folder |

## Notes

- Source inconsistency: this tutorial, the GEMINI.md page, and the CLI cheatsheet use `/memory reload`, while the commands reference ([slash-commands-management.md](../reference/slash-commands-management.md)) and parts of the configuration reference list the subcommand as `/memory refresh`. Both are reproduced as written; check `/help` in your installed version.
- Prerequisites: Gemini CLI installed and authenticated; a project directory where rules should apply.
- `GEMINI.md` files are Markdown instructions loaded automatically into every conversation; context is loaded hierarchically. Example: "Always use strict typing" globally, "Use Python 3.11" only in a backend repository.
- When told to remember something, the agent edits the appropriate memory Markdown file so the fact is loaded in future sessions. Saved facts need not be invoked explicitly (for example "My database port is 5432").
- `/memory show` prints the raw text the model receives at the start of the session (all `GEMINI.md` files and saved memories); useful to debug why a rule is ignored.
- Best practices: keep `GEMINI.md` focused and actionable; use negative constraints (for example "Do not use class components"); review periodically to remove outdated rules.
- The experimental Auto Memory feature extracts memory updates and reusable skills from past sessions automatically.
- `GEMINI.md` is Gemini CLI's own context file, distinct from `CLAUDE.md` (Claude Code, anthropic-claude-code), `AGENTS.md` (OpenAI Codex, openai-codex / OpenCode, opencode-usage).
- Source: https://geminicli.com/docs/cli/tutorials/memory-management (v0.72.1)

## Related

- [session-management-tutorial.md](./session-management-tutorial.md)
- [file-management.md](./file-management.md)
