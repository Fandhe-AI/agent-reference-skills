---
source: https://geminicli.com/docs/cli/gemini-md
---

# GEMINI.md Context Files

Give Gemini CLI persistent project instructions, split them with imports, and rename the context file.

## Signature / Usage

`GEMINI.md` at the project root:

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

Modular imports:

```markdown
# Main GEMINI.md file

This is the main content.

@./components/instructions.md

More content here.

@../shared/style-guide.md
```

Use other file names (`settings.json`):

```json
{
  "context": {
    "fileName": ["AGENTS.md", "CONTEXT.md", "GEMINI.md"]
  }
}
```

Inspect the loaded context:

```text
/memory show
```

```text
/memory reload
```

## Notes

- Load order: global `~/.gemini/GEMINI.md`, workspace and parent directories, then just-in-time files found when tools access a directory.
- All found files are concatenated and sent with every prompt; the footer shows how many are loaded.
- `@file.md` supports relative and absolute paths.
- `GEMINI.md` is Gemini CLI specific; `CLAUDE.md` is not read unless added to `context.fileName`.
- Source: https://geminicli.com/docs/cli/gemini-md (v0.72.1)

## Related

- [GEMINI.md](../references/configuration/gemini-md.md)
- [.geminiignore](../references/configuration/geminiignore.md)
