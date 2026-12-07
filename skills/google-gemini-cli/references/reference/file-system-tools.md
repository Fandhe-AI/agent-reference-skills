---
source: https://geminicli.com/docs/tools/file-system
---

# File system tools

Gemini CLI core provides tools for interacting with the local file system: `list_directory`, `read_file`, `write_file`, `glob`, `grep_search`, `replace`. All of them operate within a `rootDirectory` (the current working directory or workspace root) for security.

## Signature / Usage

Example output (`llmContent`) of `grep_search`:

```
Found 3 matches for pattern "myFunction" in path "." (filter: "*.ts"):
---
File: src/utils.ts
L15: export function myFunction() {
L22:   myFunction.call();
---
File: src/index.ts
L5: import { myFunction } from './utils';
---
```

## Options / Props

### `list_directory` (ReadFolder)

Lists the names of files and subdirectories directly within a specified path.

| Argument | Type | Description |
| --- | --- | --- |
| `dir_path` | string, required | Absolute or relative path to the directory. |
| `ignore` | array, optional | Glob patterns to exclude. |
| `file_filtering_options` | object, optional | Configuration for `.gitignore` and `.geminiignore` compliance. |

### `read_file` (ReadFile)

Reads and returns the content of a specific file. Supports text, images, audio, and PDF.

| Argument | Type | Description |
| --- | --- | --- |
| `file_path` | string, required | Path to the file. |
| `offset` | number, optional | Start line for text files (0-based). |
| `limit` | number, optional | Maximum lines to read. |

### `write_file` (WriteFile)

Writes content to a specified file, overwriting it if it exists or creating it if not. Confirmation: requires manual user approval.

| Argument | Type | Description |
| --- | --- | --- |
| `file_path` | string, required | Path to the file. |
| `content` | string, required | Data to write. |

### `glob` (FindFiles)

Finds files matching specific glob patterns across the workspace. Display name: FindFiles. File: `glob.ts`. Confirmation: No.

| Parameter | Type | Description |
| --- | --- | --- |
| `pattern` | string, required | The glob pattern to match against (for example, `"*.py"`, `"src/**/*.js"`). |
| `path` | string, optional | The absolute path to the directory to search within. If omitted, searches the tool's root directory. |
| `case_sensitive` | boolean, optional | Whether the search should be case-sensitive. Defaults to `false`. |
| `respect_git_ignore` | boolean, optional | Whether to respect .gitignore patterns when finding files. Defaults to `true`. |

Behavior: searches for files matching the glob pattern within the specified directory; returns a list of absolute paths, sorted with the most recently modified files first; ignores common nuisance directories like `node_modules` and `.git` by default. Output (`llmContent`): a message like `Found 5 file(s) matching "*.ts" within src, sorted by modification time (newest first):\nsrc/file1.ts\nsrc/subdir/file2.ts...`

### `grep_search` (SearchText)

Searches for a regular expression pattern within the content of files in a specified directory. Can filter files by a glob pattern. Returns the lines containing matches, along with their file paths and line numbers. Display name: SearchText. File: `grep.ts`. Confirmation: No.

| Parameter | Type | Description |
| --- | --- | --- |
| `pattern` | string, required | The regular expression (regex) to search for (for example, `"function\s+myFunction"`). |
| `path` | string, optional | The absolute path to the directory to search within. Defaults to the current working directory. |
| `include` | string, optional | A glob pattern to filter which files are searched (for example, `"*.js"`, `"src/**/*.{ts,tsx}"`). If omitted, searches most files (respecting common ignores). |

Behavior: uses `git grep` if available in a Git repository for speed; otherwise, falls back to system `grep` or a JavaScript-based search. Returns a list of matching lines, each prefixed with its file path (relative to the search directory) and line number.

### `replace` (Edit)

Replaces text within a file. By default, the tool expects to find and replace exactly ONE occurrence of `old_string`. Designed for precise, targeted changes and requires significant context around the `old_string` to ensure it modifies the correct location. Confirmation: requires manual user approval.

| Argument | Type | Description |
| --- | --- | --- |
| `file_path` | string, required | Path to the file. |
| `instruction` | string, required | Semantic description of the change. |
| `old_string` | string, required | Exact literal text to find. |
| `new_string` | string, required | Exact literal text to replace with. |
| `allow_multiple` | boolean, optional | If `true`, replaces all occurrences. If `false` (default), only succeeds if exactly one occurrence is found. |

## Notes

- Some parameter names here (for example `path`, `include`, `offset`) differ from the JSON argument keys listed on the tools reference (`dir_path`, `include_pattern`, `start_line`) used by policy rules; both are reproduced as written in the source.
- `read_many_files` (triggered by `@`) is listed in the tools reference but has no section on this source page.
- Follow the File management tutorial for practical examples; see Trusted folders to manage access permissions.
- These are Gemini CLI tool names; they are distinct from the Read / Write / Edit / Grep tools of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/file-system (v0.72.1, retrieved 2026-12-07)

## Related

- [tools-reference.md](./tools-reference.md)
- [tool-argument-keys.md](./tool-argument-keys.md)
- [at-commands.md](./at-commands.md)
