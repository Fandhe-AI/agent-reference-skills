---
source: https://geminicli.com/docs/reference/configuration
---

# context

Settings under the top-level `context` category of `settings.json`: context file names, directory tree, discovery limits, include directories and file filtering.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "context": {
    "fileName": ["CONTEXT.md", "GEMINI.md"],
    "includeDirectories": ["path/to/dir1", "~/path/to/dir2", "../path/to/dir3"],
    "loadFromIncludeDirectories": true,
    "fileFiltering": {
      "respectGitIgnore": false
    }
  },
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `context.fileName` | string \| string[] | `undefined` | The name of the context file or files to load into memory. Accepts either a single string or an array of strings. |
| `context.importFormat` | string | `undefined` | The format to use when importing memory. |
| `context.includeDirectoryTree` | boolean | `true` | Whether to include the directory tree of the current working directory in the initial request to the model. |
| `context.discoveryMaxDirs` | number | `200` | Maximum number of directories to search for memory. |
| `context.memoryBoundaryMarkers` | array | `[".git"]` | File or directory names that mark the boundary for GEMINI.md discovery. The upward traversal stops at the first directory containing any of these markers. An empty array disables parent traversal. Requires restart: Yes |
| `context.includeDirectories` | array | `[]` | Additional directories to include in the workspace context. Missing directories will be skipped with a warning. |
| `context.loadMemoryFromIncludeDirectories` | boolean | `false` | Controls how /memory reload loads GEMINI.md files. When true, include directories are scanned; when false, only the current directory is used. |
| `context.fileFiltering.respectGitIgnore` | boolean | `true` | Respect .gitignore files when searching. Requires restart: Yes |
| `context.fileFiltering.respectGeminiIgnore` | boolean | `true` | Respect .geminiignore files when searching. Requires restart: Yes |
| `context.fileFiltering.enableFileWatcher` | boolean | `false` | Enable file watcher updates for @ file suggestions (experimental). Requires restart: Yes |
| `context.fileFiltering.enableRecursiveFileSearch` | boolean | `true` | Enable recursive file search functionality when completing @ references in the prompt. Requires restart: Yes |
| `context.fileFiltering.enableFuzzySearch` | boolean | `true` | Enable fuzzy search when searching for files. Requires restart: Yes |
| `context.fileFiltering.customIgnoreFilePaths` | array | `[]` | Additional ignore file paths to respect. These files take precedence over .geminiignore and .gitignore. Files earlier in the array take precedence over files later in the array, e.g. the first file takes precedence over the second one. Requires restart: Yes |

## Notes

- Gemini CLI's `GEMINI.md` context files are separate from Claude Code `CLAUDE.md` memory (anthropic-claude-code skill) and OpenAI Codex `AGENTS.md` (openai-codex skill).
- Source inconsistency: the Example `settings.json` uses `context.loadFromIncludeDirectories`, but the settings table defines the key as `context.loadMemoryFromIncludeDirectories` (default `false`). The example is reproduced as written in the source.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [context-files](./context-files.md)
- [command-line-arguments](./command-line-arguments.md)
