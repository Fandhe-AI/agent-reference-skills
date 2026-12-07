---
source: https://geminicli.com/docs/reference/memport
---

# Memory Import Processor

Modularize GEMINI.md files by importing content from other files using the `@file.md` syntax.

## Signature / Usage

Use the `@` symbol followed by the path to the file you want to import:

```markdown
# Main GEMINI.md file

This is the main content.

@./components/instructions.md

More content here.

@./shared/configuration.md
```

Supported path formats:

- `@./file.md` - Import from the same directory
- `@../file.md` - Import from parent directory
- `@./components/file.md` - Import from subdirectory
- `@/absolute/path/to/file.md` - Import using absolute path

Nested imports (imported files can themselves contain imports):

```markdown
# main.md

@./header.md @./content.md @./footer.md
```

```markdown
# header.md

# Project Header

@./shared/title.md
```

## Options / Props

### processImports(content, basePath, debugMode?, importState?)

Processes import statements in GEMINI.md content. Returns `Promise<ProcessImportsResult>`: object containing processed content and import tree.

| Parameter | Type | Description |
| --- | --- | --- |
| `content` | string | The content to process for imports |
| `basePath` | string | The directory path where the current file is located |
| `debugMode` | boolean (optional) | Whether to enable debug logging (default: false) |
| `importState` | ImportState (optional) | State tracking for circular import prevention |

```typescript
interface ProcessImportsResult {
  content: string; // The processed content with imports resolved
  importTree: MemoryFile; // Tree structure showing the import hierarchy
}
```

```typescript
interface MemoryFile {
  path: string; // The file path
  imports?: MemoryFile[]; // Direct imports, in the order they were imported
}
```

### validateImportPath(importPath, basePath, allowedDirectories)

Validates import paths to ensure they are safe and within allowed directories. Returns boolean: whether the import path is valid.

| Parameter | Type | Description |
| --- | --- | --- |
| `importPath` | string | The import path to validate |
| `basePath` | string | The base directory for resolving relative paths |
| `allowedDirectories` | string[] | Array of allowed directory paths |

### findProjectRoot(startDir)

Finds the project root by searching for a `.git` directory upwards from the given start directory. Implemented as an **async** function using non-blocking file system APIs to avoid blocking the Node.js event loop. Returns `Promise<string>`: the project root directory (or the start directory if no `.git` is found).

| Parameter | Type | Description |
| --- | --- | --- |
| `startDir` | string | The directory to start searching from |

## Notes

### Safety features

- **Circular import detection:** The processor automatically detects and prevents circular imports (for example `file-a.md` importing `./file-b.md` which imports `./file-a.md`).
- **File access security:** The `validateImportPath` function ensures that imports are only allowed from specified directories, preventing access to sensitive files outside the allowed scope.
- **Maximum import depth:** To prevent infinite recursion, there's a configurable maximum import depth (default: 5 levels).

### Error handling

- Missing files: the import fails gracefully with an error comment in the output.
- File access errors: permission issues or other file system errors are handled gracefully with appropriate error messages.

### Code region detection

The import processor uses the `marked` library to detect code blocks and inline code spans, ensuring that `@` imports inside these regions are properly ignored.

### Import tree structure

The processor returns an import tree that shows the hierarchy of imported files. It preserves the order that files were imported and shows the complete import chain for debugging purposes. The import tree is mainly for clarity during development and has limited relevance to LLM consumption.

```
Memory Files
 L project: GEMINI.md
            L a.md
              L b.md
                L c.md
              L d.md
                L e.md
                  L f.md
            L included.md
```

### Best practices

1. Use descriptive file names for imported components
2. Keep imports shallow - avoid deeply nested import chains
3. Document your structure - maintain a clear hierarchy of imported files
4. Test your imports - ensure all referenced files exist and are accessible
5. Use relative paths when possible for better portability

### Troubleshooting

1. Import not working: check that the file exists and the path is correct
2. Circular import warnings: review your import structure for circular references
3. Permission errors: ensure the files are readable and within allowed directories
4. Path resolution issues: use absolute paths if relative paths aren't resolving correctly

Enable debug mode to see detailed logging of the import process:

```typescript
const result = await processImports(content, basePath, true);
```

### Distinction

- The source compares this to Claude Code's `/memory` (`claude.md`) approach, which produces a flat, linear document by concatenating all included files. This page documents Gemini CLI's `GEMINI.md` `@file.md` imports, which are distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) memory files.
- Source: https://geminicli.com/docs/reference/memport (v0.72.1, retrieved 2026-12-07)

## Related

- [memory-files.md](./memory-files.md)
- [slash-commands-management.md](./slash-commands-management.md)
