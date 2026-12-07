---
source: https://geminicli.com/docs/reference/configuration
---

# Context files (hierarchical instructional context)

While not strictly configuration for the CLI's behavior, context files (defaulting to `GEMINI.md` but configurable via the `context.fileName` setting) are crucial for configuring the instructional context (also referred to as "memory") provided to the Gemini model. The CLI includes UI elements, such as an indicator in the footer showing the number of loaded context files, to keep you informed about the active context.

## Signature / Usage

Example context file content (for example, `GEMINI.md`), a conceptual example of a context file at the root of a TypeScript project:

```markdown
# Project: My Awesome TypeScript Library

## General Instructions:

- When generating new TypeScript code, follow the existing coding style.
- Ensure all new functions and classes have JSDoc comments.
- Prefer functional programming paradigms where appropriate.
- All code should be compatible with TypeScript 5.0 and Node.js 20+.

## Coding Style:

- Use 2 spaces for indentation.
- Interface names should be prefixed with `I` (for example, `IUserService`).
- Private class members should be prefixed with an underscore (`_`).
- Always use strict equality (`===` and `!==`).

## Specific Component: `src/api/client.ts`

- This file handles all outbound API requests.
- When adding new API call functions, ensure they include robust error handling
  and logging.
- Use the existing `fetchWithRetry` utility for all GET requests.

## Regarding Dependencies:

- Avoid introducing new external dependencies unless absolutely necessary.
- If a new dependency is required, state the reason.
```

The more relevant and precise your context files are, the better the AI can assist you. Project-specific context files are highly encouraged to establish conventions and context.

- **Hierarchical loading and precedence:** The CLI implements a sophisticated hierarchical memory system by loading context files (for example, `GEMINI.md`) from several locations. Content from files lower in this list (more specific) typically overrides or supplements content from files higher up (more general). The exact concatenation order and final context can be inspected using the `/memory show` command. The typical loading order is:
  1. **Global context file:**
      - Location: `~/.gemini/<configured-context-filename>` (for example, `~/.gemini/GEMINI.md` in your user home directory).
      - Scope: Provides default instructions for all your projects.
  2. **Project root and ancestors context files:**
      - Location: The CLI searches for the configured context file in the current working directory and then in each parent directory up to either the project root (identified by a `.git` folder) or your home directory.
      - Scope: Provides context relevant to the entire project or a significant portion of it.
  3. **Sub-directory context files (contextual/local):**
      - Location: The CLI also scans for the configured context file in subdirectories _below_ the current working directory (respecting common ignore patterns like `node_modules`, `.git`, etc.). The breadth of this search is limited to 200 directories by default, but can be configured with the `context.discoveryMaxDirs` setting in your `settings.json` file.
      - Scope: Allows for highly specific instructions relevant to a particular component, module, or subsection of your project.
- **Concatenation and UI indication:** The contents of all found context files are concatenated (with separators indicating their origin and path) and provided as part of the system prompt to the Gemini model. The CLI footer displays the count of loaded context files, giving you a quick visual cue about the active instructional context.
- **Importing content:** You can modularize your context files by importing other Markdown files using the `@path/to/file.md` syntax. The source points to the Memory Import Processor documentation.
- **Commands for memory management:**
  - Use `/memory refresh` to force a re-scan and reload of all context files from all configured locations. This updates the AI's instructional context.
  - Use `/memory show` to display the combined instructional context currently loaded, allowing you to verify the hierarchy and content being used by the AI.
  - The source points to the Commands documentation for full details on the `/memory` command and its sub-commands (`show` and `reload`).

## Notes

- `GEMINI.md` is Gemini CLI's own context file; it is separate from Claude Code `CLAUDE.md` memory (anthropic-claude-code skill), OpenAI Codex `AGENTS.md` (openai-codex skill) and OpenCode `AGENTS.md` instructions (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [context](./settings-context.md)
- [configuration-layers](./configuration-layers.md)
