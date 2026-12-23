---
source: https://antigravity.google/docs/cli/commands/codesearch
---

# /codesearch

**Removed from Antigravity CLI.** Kept as reference for older CLI versions.

## Signature / Usage

Available on: older Antigravity CLI versions only (removed from the current CLI)

The `/codesearch` command (and its aliases `/cs` and `/search`) has been removed from Antigravity CLI. It is no longer listed in `/help` or `/` autocomplete, and running it prints `The code search feature has been removed.` Ask the agent directly to search your workspace instead. The sections below remain as reference for older CLI versions.

Interactively search the code in your workspace from inside the TUI, without leaving your session or interrupting the agent.

### Overview

The `/codesearch` command opens a full-screen **Code Search** panel that runs a search across your current workspace and shows the matches grouped by file, with surrounding context and the matched text highlighted. It’s handy for quickly locating a symbol, string, or pattern and then jumping straight to the file at the matching line. `/codesearch` directly queries your workspace and returns results instantly.

The command has two aliases: `/cs` and `/search`.

### Running a search

To search your workspace from the TUI, follow these steps:

1. Type `/codesearch` followed by your query in the prompt box.
2. Press Enter.

```text
/codesearch UserSession
```

The **Code Search** panel opens and streams results progressively as matches are found, showing a live result count in the header and grouping matches by file. Each match is displayed with one line of context above and below, with the matched text highlighted:

### Query syntax

By default, queries are interpreted as **regular expressions** and matching is case-insensitive unless your query contains an uppercase letter (smart case).

#### Literal (fixed-string) matching

Add `-F` (or `--literal`) anywhere in the query to disable regular expressions and match the text literally. This is useful when your query contains regex metacharacters such as `.`, `(`, or `*`:

```text
/codesearch -F map[string]*UserSession
```

#### Filtering by file path

Restrict a search to certain files with `f:` (aliases `file:` and `path:`) followed by a glob. Prefix the filter with `-` to _exclude_ matching files instead:

```text
/codesearch f:store.go Session
```

```text
/codesearch -f:*_test.go NewUserSession
```

### Opening a file and commenting on lines

Code Search is more than a viewer—you can open any result and give the agent precise, line-level feedback without leaving the CLI.

#### Open a result

Highlight a match with ↑ / ↓ and press Enter to open that file in the built-in file viewer, scrolled to the matching line. Use Ctrl + G instead to open it in your external editor.

Inside the file viewer, the footer shows the available actions:

```text
↑/↓ scroll · pgup/pgdown page · shift+g bottom · g top · c comment · ctrl+g editor · / search
```

#### Comment on a specific line

To attach a comment to a specific line in the file viewer, follow these steps:

1. Move the cursor (↑ / ↓) to the line you want to annotate.
2. Press C to open the inline comment editor for that line.
3. Type your note. Use Shift + Enter (or Alt + Enter) for a new line, and press Enter to save it.

A saved comment is stored against that line and marked with a 💬 icon in the gutter. Repeat for as many lines as you like. To remove a comment, place the cursor on the line and press the delete key (D).

#### Send your comments to the agent

When you leave the file viewer with Esc, any pending comments are collected and the CLI asks whether to send them:

- **Y (send + close)**: Your comments are delivered to the agent as your next message, formatted as `<file>:<line>: <comment>` so the model knows which lines you mean.
- **N (discard + close)**: Exit without sending.
- **Esc**: Cancel and keep editing.

This makes Code Search a fast way to find relevant code and hand the agent targeted, line-anchored instructions in a single flow.

## Options / Props

### Navigation and controls

The panel is keyboard-driven:

| Key | Action |
| --- | --- |
| ↑ / ↓ (or K / J) | Move between individual matches |
| ← / → | Jump to the previous / next file group |
| Enter | Open the highlighted result in the file viewer at the matching line |
| Ctrl + G | Open the highlighted result in your external editor at the matching line |
| Esc | Close the panel and return to the prompt, canceling any search still in progress |

## Notes

- Removed from Antigravity CLI; the page is kept upstream as reference for older CLI versions.
- Source: https://antigravity.google/docs/cli/commands/codesearch (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [command-resume.md](./command-resume.md)
- [command-diff.md](./command-diff.md)
- [prompting.md](./prompting.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
