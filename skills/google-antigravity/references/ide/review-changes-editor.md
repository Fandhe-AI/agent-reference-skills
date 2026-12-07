---
source: https://antigravity.google/docs/ide/review-changes-editor
---

# Review changes in the editor

When the agent edits files, its changes appear inline in your editor with **Accept** and **Reject** above each change. Available on: IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.

## Signature / Usage

Shortcuts (`Option+...` on macOS):

```text
Alt+Enter
Option+Enter
Alt+Shift+Enter
Option+Shift+Enter
```

`Alt+Enter` (`Option+Enter` on macOS) accepts the focused change; `Alt+Shift+Enter` (`Option+Shift+Enter` on macOS) rejects it. In the Agent side panel, the bar above the prompt input lists the files with pending changes, with **Reject all** and **Accept all** buttons, and **Review** on a turn's summary of changed files takes you to its changes in the editor.

## Options / Props

| Action | Shortcut |
| --- | --- |
| Accept the focused change | `Alt+Enter` (`Option+Enter` on macOS) |
| Reject the focused change | `Alt+Shift+Enter` (`Option+Shift+Enter` on macOS) |
| Add a comment on selected lines | `Cmd+Alt+M` (`Ctrl+Alt+M` on Windows/Linux), or click **+** in the gutter |

## Notes

- New and changed lines are highlighted inline.
- Just like with artifacts, you can comment on the code to communicate with the agent. Select the lines, press `Cmd+Alt+M` (`Ctrl+Alt+M` on Windows/Linux) or click **+** in the gutter, type your comment, and click **Add Comment to Chat**. The comment is queued for your next prompt.
- This page covers the Antigravity IDE. To review diffs and commit changes in the Antigravity App or the Antigravity CLI, see the Review changes page in the same docs (https://antigravity.google/docs/review-changes).
- Source: https://antigravity.google/docs/ide/review-changes-editor (retrieved 2026-12-07)

## Related

- [agent-side-panel](./agent-side-panel.md)
- [vscode](./vscode.md)
