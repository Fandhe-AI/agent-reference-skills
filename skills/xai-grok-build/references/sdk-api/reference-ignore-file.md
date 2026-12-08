---
source: https://docs.grok.com/build/agents-window/reference/ignore-file
---

# Ignore File (.cursorignore)

Control which directories and files Grok Build can access using a `.cursorignore` file in your root directory. `.cursorignore` and `.cursorindexingignore` are Agents Window features; the Terminal UI reads neither.

## Signature / Usage

Adapted (not in the official docs): the descriptions are on their own comment lines; in `.gitignore`-style files a `#` after a pattern is part of the pattern, not a comment.

```gitignore
# Specific file
config.json
# Directory
dist/
# File extension
*.log
# Nested directories
**/logs
# Exclude from ignore (negate)
!app/
```

```gitignore
# Ignore all files in public folder
public/*

# This works, as the file exists at the top level
!public/index.html

# This doesn't work - cannot re-include files from nested directories
!public/assets/style.css
```

Adapted (not in the official docs): the trailing comment is moved to its own line, for the same reason.

```gitignore
public/assets/*
# This file is now accessible
!public/assets/style.css
```

## Options / Props

| Pattern | Meaning |
| --- | --- |
| `*` | Matches any characters except `/` |
| `**` | Matches any characters including `/` |
| `?` | Matches a single character |
| `!` | Negates a pattern (un-ignores a previously ignored path) |
| `#` at line start | Comment |
| trailing spaces | Ignored unless escaped with `\` |

## Notes

- Blocked from: code accessible by Agent and Tab, and code accessible via @ mention references. The terminal and MCP server tools used by Agent cannot block access to code governed by `.cursorignore`.
- Purpose: security (restrict API keys, credentials and secrets; complete protection isn't guaranteed due to LLM unpredictability) and performance (exclude irrelevant parts of large codebases or monorepos).
- Hierarchical ignore: enable Grok Build Settings, Indexing, Ignore Files, Hierarchical `.cursorignore` to search parent directories for `.cursorignore` files.
- Global ignore list (user settings) is empty by default; common patterns: `**/.env`, `**/.env.*`, `**/credentials.json`, `**/secrets.json`, `**/*.key`, `**/*.pem`, `**/id_rsa`.
- Ignored by default: everything in `.gitignore` plus a default list (lockfiles such as `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `*.lock`; `.env*`; VCS folders `.git/`, `.svn/`, `.hg/`; binaries, archives, office documents, images, audio/video, fonts such as `*.png`, `*.pdf`, `*.zip`, `*.woff2`; `*.csv`, `*.parquet`, `*.svg`; dependency and cache folders such as `node_modules/`, `.venv/`, `__pycache__/`, `.next/`, `.cache/`). Override with a `!` prefix in `.cursorignore`. The full list is on the official page.
- Negation limitation: you cannot re-include a file if a parent directory is excluded via `*`; excluded directories are not traversed, so patterns on contained files have no effect. This matches `.gitignore` negation behavior in nested directories.
- Troubleshooting: test patterns with `git check-ignore -v [file]`.
- Adapted from the official docs: the source writes descriptions after the patterns on the same line (`config.json      # Specific file`, `!public/assets/style.css # This file is now accessible`). In `.gitignore` syntax, which this page follows, only a `#` at the start of a line begins a comment, so a copied line would match `config.json      # Specific file` literally. The examples put each description on its own comment line.
- Source: https://docs.grok.com/build/agents-window/reference/ignore-file (retrieved 2026-12-07)

## Related

- [permissions.json reference](./reference-permissions.md)
- [sandbox.json reference](./reference-sandbox.md)
