---
source: https://geminicli.com/docs/cli/gemini-md
---

# Project context (GEMINI.md)

Context files, which use the default name `GEMINI.md`, provide instructional context to the Gemini model: project-specific instructions, a persona, or coding style guides. Instructions are defined once instead of repeated in every prompt.

## Signature / Usage

```markdown
# Project: My TypeScript Library

## General Instructions

- When you generate new TypeScript code, follow the existing coding style.
- Ensure all new functions and classes have JSDoc comments.
- Prefer functional programming paradigms where appropriate.

## Coding Style

- Use 2 spaces for indentation.
- Prefix interface names with `I` (for example, `IUserService`).
- Always use strict equality (`===` and `!==`).
```

## Options / Props

### Context hierarchy

The CLI loads context files in this order, concatenates all found files, and sends them to the model with every prompt.

| Order | Kind | Location | Scope |
| --- | --- | --- | --- |
| 1 | Global context file | `~/.gemini/GEMINI.md` | Default instructions for all projects. |
| 2 | Environment and workspace context files | `GEMINI.md` files in the configured workspace directories and their parent directories | Context relevant to the projects currently being worked on. |
| 3 | Just-in-time (JIT) context files | When a tool accesses a file or directory, `GEMINI.md` files in that directory and its ancestors up to a trusted root | Highly specific instructions for particular components, discovered only when needed. |

### `/memory` command

| Command | Description |
| --- | --- |
| `/memory show` | Displays the full, concatenated content of the current hierarchical memory. |
| `/memory reload` | Forces a re-scan and reload of all `GEMINI.md` files from all configured locations. |

## Notes

- The CLI footer displays the number of loaded context files.
- Large `GEMINI.md` files can be split by importing content from other files using the `@file.md` syntax, with relative and absolute paths. Example:

```markdown
# Main GEMINI.md file

This is the main content.

@./components/instructions.md

More content here.

@../shared/style-guide.md
```

- The default filename can be changed in `settings.json` with the `context.fileName` property, which takes a name or a list of names:

```json
{
  "context": {
    "fileName": ["AGENTS.md", "CONTEXT.md", "GEMINI.md"]
  }
}
```

- `GEMINI.md` is read by Gemini CLI only. It is distinct from Claude Code's `CLAUDE.md` (anthropic-claude-code skill), OpenAI Codex's `AGENTS.md` handling (openai-codex skill) and OpenCode's instructions (opencode-usage skill), although `context.fileName` can be set to include `AGENTS.md`.
- Source: https://geminicli.com/docs/cli/gemini-md (v0.72.1)

## Related

- [Ignoring files (.geminiignore)](./geminiignore.md)
- [System prompt override](./system-prompt-override.md)
- [Custom commands](./custom-commands.md)
