---
source: https://geminicli.com/docs/reference/commands
---

# At commands (@)

`@` commands include the content of files or directories as part of your prompt to Gemini, with git-aware filtering.

## Signature / Usage

```text
@path/to/your/file.txt Explain this text.
@src/my_project/ Summarize the code in this directory.
What is this file about? @README.md
@My\ Documents/file.txt
```

## Options / Props

| Form | Description |
| --- | --- |
| `@<path_to_file_or_directory>` | Inject the content of the specified file or files into your current prompt. Useful for asking questions about specific code, text, or collections of files. |
| `@` (lone at symbol) | If you type a lone `@` symbol without a path, the query is passed as-is to the Gemini model. |

## Notes

- If a path to a single file is provided, the content of that file is read.
- If a path to a directory is provided, the directory path is resolved and passed to the model so it can inspect or list the directory using its tools without eagerly reading every nested file into the prompt.
- Spaces in paths should be escaped with a backslash (for example, `@My\ Documents/file.txt`).
- The command uses the `read_many_files` tool internally. The content is fetched and then inserted into your query before being sent to the Gemini model.
- **Git-aware filtering:** By default, git-ignored files (like `node_modules/`, `dist/`, `.env`, `.git/`) are excluded. This behavior can be changed via the `context.fileFiltering` settings.
- **File types:** The command is intended for text-based files. Binary files or very large files might be skipped or truncated by the underlying `read_many_files` tool; the tool indicates if files were skipped.
- **Output:** The CLI shows a tool call message indicating that `read_many_files` was used, along with the status and the path(s) processed.
- **Errors:** If the path after `@` is not found or is invalid, an error message is displayed, and the query might not be sent to the Gemini model, or it will be sent without the file content. If `read_many_files` encounters an error (for example, permission issues), this is also reported.
- This is the Gemini CLI `@` syntax; it is distinct from the `@file` conventions of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/commands (v0.72.1, retrieved 2026-12-07)

## Related

- [file-system-tools.md](./file-system-tools.md)
- [memory-import.md](./memory-import.md)
- [shell-mode.md](./shell-mode.md)
