---
source: https://antigravity.google/docs/ide/tab
---

# Antigravity IDE: Tab and navigation

Core navigation and completion tools in the Antigravity IDE: **Supercomplete** and **Tab-to-Jump**. Available on: Antigravity IDE.

## Signature / Usage

Tab Speed values:

```text
Fast
Slow
```

### Supercomplete

Supercomplete provides code suggestions in a region near your current cursor position.

- **File-wide suggestions**: Suggestions can modify code throughout the document, handling tasks like changing variable names or updating separate function definitions simultaneously.
- **Inline preview**: Suggested insertions appear as gray text in the editor, and suggested deletions are highlighted in red and struck through.
- **Missing imports**: Supercomplete can also suggest a missing import at the top of the file.
- **Accepting**: Press Tab to accept the changes, or press Esc to dismiss them.

### Tab-to-Jump

Tab-to-Jump is a fluid navigation tool that suggests the next logical place in your document to move your cursor to.

- **Navigation**: A **Tab to Jump** label appears at the end of the line where Antigravity predicts your next edit, for example after you accept a suggestion.
- **Accepting**: Press Tab to immediately move your cursor to that location.

## Options / Props

Click **Tab Settings** in the status bar:

| Setting | Values | Description |
| --- | --- | --- |
| Suggestions in Editor | on / off | Turns Tab suggestions in the editor on or off. |
| Tab Speed | `Fast` (default), `Slow` | Controls the responsiveness of suggestions. `Fast` provides rapid-fire suggestions; `Slow` waits for more context before suggesting. |
| Tab to Jump | on / off | Turns Tab-to-Jump on or off. |

## Notes

- Source: https://antigravity.google/docs/ide/tab (retrieved 2026-12-07)

## Related

- [agent-side-panel](./agent-side-panel.md)
