---
source: https://antigravity.google/docs/cli/commands/diff
---

# /diff

View and review workspace changes, commit history, and agent turn diffs interactively within the TUI.

## Signature / Usage

Type `/diff` in the prompt box and press Enter to open the **Interactive Diff Viewer**:

```text
/diff
```

## Options / Props

File list view (All Changes and Per Turn views):

| Key | Action |
| --- | --- |
| ← / → (or Tab) | Switch views (All Changes > Per Turn > Commit Tree) |
| ↑ / ↓ (or K / J) | Navigate file list |
| \[ / \] | Jump to the first file of the previous or next turn (Per Turn view) |
| Enter | Open selected file's Detail View |
| / | Search the diffs of all listed files, and then open the first match |
| Esc | Clear the search, or exit Diff Viewer |

File detail view:

| Key | Action |
| --- | --- |
| ↑ / ↓ (or K / J) | Move the cursor up or down one line |
| Shift + ↑ / ↓ (or Ctrl + U / Ctrl + D) | Scroll diff by half a page |
| PgUp / PgDn | Scroll diff by page |
| → / ← | Switch to the next or previous file (preserving each file's cursor and scroll position) |
| \[ / \] | Open the previous or next turn's diff (Per Turn view) |
| N / Shift + N | Jump to the next or previous change block across files, or to the next or previous match while a search is active |
| / | Search the diff |
| F | Switch between the changes only and the full file |
| Ctrl + O | Show or hide the unchanged lines folded nearest the cursor |
| C | Add/edit comment on the current line |
| D | Delete comment on the current line |
| Esc | Clear the search, or return to File List View |

Commit Tree view:

| Key | Action |
| --- | --- |
| ↑ / ↓ (or K / J) | Navigate commit history |
| ← / → (or Tab) | Switch views |
| Enter | List the files that the selected commit changed in the **All Changes** view |
| Esc | Exit Diff Viewer |

Unsent Comments screen:

| Key | Action |
| --- | --- |
| Y | Send comments to the agent and exit |
| N | Exit without sending comments |
| Esc | Return to File List View |

## Notes

- Available on: Antigravity CLI. The `/diff` command is for the Antigravity CLI; to review diffs, comment on lines, and commit changes in the Antigravity App, see https://antigravity.google/docs/review-changes.
- The viewer is a full-screen panel with three views, switched with ← / → (or Tab): **All Changes** (all modified and untracked files in the active workspace; supports Git, Mercurial (Hg), and Jujutsu (JJ) automatically), **Per Turn** (changes the agent introduced in each turn of the current conversation), and **Commit Tree** (an interactive commit graph of the repository).
- `/diff` opens in the **All Changes** view, or shows **No uncommitted changes** if there aren't any. Enter on a file opens its **Detail View**: a syntax-highlighted unified diff matching your color scheme, with word-level highlights on modified lines and automatic line wrapping. The top-right header tracks position as `change A/B · file X/Y` (or `match A/B` while a search is active; `file X/Y` is omitted when only one file changed).
- In the Detail View, ←/→ switches between files without returning to the list; each file opens at its first change with leading context and remembers your cursor and scroll position. N/Shift + N continues automatically into the next or previous file's changes and wraps around the file list. In **Per Turn** view, \[/\] jumps to the previous or next turn's diff without leaving the detail view.
- Comment workflow: move the cursor to a line, press C to open a comment input below the line, type feedback and press Enter to save (or Esc to cancel). Saved comments are marked in the diff; highlight the line and press D to delete one. Press Esc to return to the file list and Esc again to exit `/diff`; if you have unsent comments, the **Unsent Comments** screen appears. Y sends the comments, formatted and sent to the agent as your next prompt, to steer its next turn; N discards them.
- In **Commit Tree** view, highlight a commit and press Enter to list the files it changed in the **All Changes** view, then press Enter on a file to review its diff.
- Source: https://antigravity.google/docs/cli/commands/diff (retrieved 2026-12-07)

## Related

- [conversations.md](./conversations.md)
- [reference-slash-commands.md](./reference-slash-commands.md)
- [reference-settings.md](./reference-settings.md)
- [reference-keybindings.md](./reference-keybindings.md)
- [review-changes.md](../app-agent/review-changes.md)
