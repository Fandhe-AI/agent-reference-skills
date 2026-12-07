---
source: https://antigravity.google/docs/cli/commands/codesearch
---

# /codesearch

Interactively search the code in your workspace from inside the TUI, without leaving your session or interrupting the agent.

## Signature / Usage

Type `/codesearch` followed by your query in the prompt box, then press Enter:

```text
/codesearch UserSession
```

Literal (fixed-string) matching:

```text
/codesearch -F map[string]*UserSession
```

Filter by file path:

```text
/codesearch f:store.go Session
```

Exclude files by path:

```text
/codesearch -f:*_test.go NewUserSession
```

## Options / Props

Aliases: `/cs` and `/search`.

Query syntax:

| Syntax | Description |
| --- | --- |
| (default) | Queries are interpreted as regular expressions; matching is case-insensitive unless the query contains an uppercase letter (smart case). |
| `-F` (or `--literal`) | Anywhere in the query: disables regular expressions and matches the text literally (useful for metacharacters such as `.`, `(`, or `*`). |
| `f:` (aliases `file:`, `path:`) | Followed by a glob; restricts the search to matching files. Prefix with `-` to exclude matching files instead. |

Code Search panel keys:

| Key | Action |
| --- | --- |
| ↑ / ↓ (or K / J) | Move between individual matches |
| ← / → | Jump to the previous / next file group |
| Enter | Open the highlighted result in the file viewer at the matching line |
| Ctrl + G | Open the highlighted result in your external editor at the matching line |
| Esc | Close the panel and return to the prompt, canceling any search still in progress |

File viewer footer actions:

```text
↑/↓ scroll · pgup/pgdown page · shift+g bottom · g top · c comment · ctrl+g editor · / search
```

Prompt shown when leaving the file viewer with pending comments:

| Key | Action |
| --- | --- |
| Y | Send + close: comments are delivered to the agent as your next message, formatted as `<file>:<line>: <comment>`. |
| N | Discard + close: exit without sending. |
| Esc | Cancel and keep editing. |

## Notes

- Available on: Antigravity CLI.
- The command opens a full-screen **Code Search** panel that runs a search across your current workspace and shows matches grouped by file, with one line of context above and below and the matched text highlighted. Results stream progressively with a live result count in the header. `/codesearch` directly queries your workspace and returns results instantly.
- To comment on a line in the file viewer: move the cursor (↑ / ↓) to the line, press C to open the inline comment editor, type your note (Shift + Enter or Alt + Enter for a new line), and press Enter to save. A saved comment is marked with a 💬 icon in the gutter. To remove a comment, place the cursor on the line and press the delete key (D).
- Pending comments are collected when you leave the file viewer with Esc, and the CLI asks whether to send them to the agent.
- Source: https://antigravity.google/docs/cli/commands/codesearch (retrieved 2026-12-07)

## Related

- [command-resume.md](./command-resume.md)
- [command-diff.md](./command-diff.md)
- [prompting.md](./prompting.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
