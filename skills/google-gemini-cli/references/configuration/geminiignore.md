---
source: https://geminicli.com/docs/cli/gemini-ignore
---

# Ignoring files (.geminiignore)

`.geminiignore` excludes paths from tools that support it, similar to `.gitignore` (Git) and `.aiexclude` (Gemini Code Assist). Excluded files remain visible to other services such as Git.

## Signature / Usage

```
# Exclude your /packages/ directory and all subdirectories
/packages/

# Exclude your apikeys.txt file
apikeys.txt
```

## Options / Props

| Pattern | Meaning |
| --- | --- |
| Blank lines and lines starting with `#` | Ignored. |
| `*`, `?`, `[]` | Standard glob patterns are supported. |
| `/` at the end | Only matches directories. |
| `/` at the beginning | Anchors the path relative to the `.geminiignore` file. |
| `!` | Negates a pattern. |

## Notes

- Create a file named `.geminiignore` in the root of your project directory to enable it. To remove paths, delete the relevant lines.
- Tools that respect this file exclude matching files and directories from their operations. For example, when you use the `@` command to share files, any paths in `.geminiignore` are automatically excluded.
- You can update `.geminiignore` at any time. To apply the changes, you must restart your Gemini CLI session.
- Wildcard example:

```
# Exclude all .md files
*.md
```

- Negation example:

```
# Exclude all .md files except README.md
*.md
!README.md
```

- The settings `context.fileFiltering.respectGeminiIgnore` and `context.fileFiltering.customIgnoreFilePaths` control this behavior (see Settings reference tables).
- Source: https://geminicli.com/docs/cli/gemini-ignore (v0.72.1)

## Related

- [Project context (GEMINI.md)](./gemini-md.md)
- [Settings reference tables](./settings-reference.md)
