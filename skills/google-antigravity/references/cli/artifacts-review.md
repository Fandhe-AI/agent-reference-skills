---
source: https://antigravity.google/docs/cli/artifacts
---

# Reviewing artifacts

Audit generated code, review implementation proposals, attach line-level feedback comments, and verify visual media assets before applying edits to your local filesystem.

## Signature / Usage

When the agent produces or modifies files, a notification updates in your TUI status bar (`/artifact to review`). Press Ctrl + R inside the prompt box to open the full-screen **Artifact Picker** panel.

```text
Action required (10 left)
› [ ] new release_notes.md   open  approve reject
  utils.py
  [ ] new performance_report.md
  api_client.py
  config_manager.py
  [ ] new user_guide.md
  run_tests.py
  data_processor.py
  [ ] new system_architecture.md
  [ ] new project_overview.md

Keyboard: ↑/↓ Navigate  y/n Approve/reject  shift+a Approve all  p Preview  esc Done
```

An **artifact** is a structured deliverable created by the agent (Markdown outlines such as implementation plans, code diffs, architecture diagrams, visual media files). The TUI has two layers: the **Artifact picker overlay** (checklist with review status markers, quick preview toggles, collapsible folders) and the **Artifact detail viewer** (full-screen audit with inline commenting, syntax highlighting, diagram scaling).

### Picker keybindings

| Key | TUI Command | Action Behavior |
| --- | --- | --- |
| ↑ / ↓ | `navigation.up` / `navigation.down` | Scrolls highlighted selections up and down through the list of entries. |
| h / l | `navigation.left` / `navigation.right` | Focuses and toggles between inline row buttons: **open**, **approve**, and **reject** (← / → also work). |
| p | `—` | Toggles a **quick inline file preview**. This opens a 12-line truncated and indented code block preview directly under the selected row. |
| y | `confirm.yes` | Instantly approves the highlighted file. The status marker updates to a green checkmark (`✓ approved`). |
| n | `confirm.no` | Instantly rejects the highlighted file. The status marker updates to a red cross (`✗ rejected`). |
| Shift + A | `—` | Bulk-approves all pending actionable files in one action. |
| Shift + R | `—` | Bulk-rejects all pending actionable files in one action. |
| Enter | `cli.enter` | Executes the active focused button. If the `open` button is focused, it launches the full-screen detail viewer. |
| Esc | `cli.escape` | Saves your active review state, submits approvals/rejections back to the agent thread, and returns focus to the prompt box. |

### Code files and media

- **Actionable code files**: code, configuration files, and plan Markdown files that require explicit approvals.
- **Collapsible media drawer**: PNG, JPG, WebP, SVG, MP4, or WebM files are grouped into a **Media** drawer. Press Enter on the **Media** header to expand or collapse; press Enter on an item to open it in the OS native media viewer.

### Detail viewer

Select `open` (or press Enter on a code row) to open the **Artifact Detail Viewer**.

- Scroll with `j`/`k` (or arrow keys); `g` jumps to the top, Shift + G to the bottom; `l` toggles the line number gutter.
- Line comments: position the cursor on a line, press `c` to open an inline multi-line editor, press Esc to save and submit (the line shows `💬`); press `d` on a commented line to delete the comment.
- Mermaid diagrams: press `m` to cycle render modes (Kitty graphics image, ASCII box art (default), raw code). In Kitty graphics mode, Ctrl + \= zooms in and Ctrl + \- zooms out.
- Esc closes the viewer and returns to the picker.

## Notes

- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/artifacts (retrieved 2026-12-07)

## Related

- [conversations.md](./conversations.md)
- [reference-keybindings.md](./reference-keybindings.md)
- [vim-editor-mode.md](./vim-editor-mode.md)
