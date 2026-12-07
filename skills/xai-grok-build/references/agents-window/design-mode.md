---
source: https://docs.grok.com/build/agents-window/agent/design-mode
---

# Design mode

Design Mode lets you direct agents by leaving notes on your running app. Open the browser in the Agents Window, click **Annotate**, and point at an element, an area, or text on the page; Grok Build sends each note to the agent with the context it needs.

## Signature / Usage

Toggle Design Mode (also listed in the command palette as **Toggle Design Mode**):

```text
Cmd+Shift+D
```

## Options / Props

### Keyboard shortcuts

| Action | Shortcut |
| --- | --- |
| Toggle Design Mode | `Cmd+Shift+D` / `Ctrl+Shift+D` |
| Add elements to a note | `Shift` + click |
| Highlight the parent or child element | `Arrow Up` or `Arrow Down` |
| Mark an area | Drag |
| Edit text on the page | Double-click |
| Send or save a note | `Return` / `Enter` |
| Add a note or text edit to the chat input | `Cmd+L` / `Ctrl+L` |
| Add an element to the chat input | `Option` / `Alt` + click |
| Undo markup | `Cmd+Z` / `Ctrl+Z` |
| Cancel the current step or exit | `Esc` |

### Ways to direct the agent

| Method | Description |
| --- | --- |
| Select an element | Click any element to select it and open a note, then type the change. |
| Select multiple elements | Hold `Shift` and click more elements to add them to the same note. |
| Mark an area | Drag across the page to box in an area. Hold `Shift` to lock the drag to one axis, or `Option` / `Alt` to draw the box from its center. Markup tools: Draw, Ellipse, Rectangle, Arrow. |
| Edit text in place | Double-click a text element. Press `Return` / `Enter` to save or `Esc` to revert. Text edits always wait for Send. |
| Edit CSS properties | On a single-element note, click **Edit CSS properties** to open a CSS inspector; the edits are sent with the note. |
| Dictate a note | Click or hold the **Dictate** button once a note has text or CSS edits. |

## Notes

- Open: click **Annotate** in the browser toolbar, or focus the browser and press `Cmd+Shift+D` / `Ctrl+Shift+D`. Exit via the hint-row exit button, the shortcut again, or `Esc`.
- Annotate is available in Grok Build 3.24.18 or later. Earlier versions show a pen icon labeled **Design Mode** in the browser toolbar.
- **Batch edits** switch (starts off): off means `Return` / `Enter` sends the note right away (button reads **Send note**); on means notes collect as numbered pins and a **Send** button with a count replaces **Annotate**; one click sends every pending note as one message. Sending every pending note also exits Design Mode. **Clear All** removes pending notes.
- What the agent sees: your text, element details (tag, id, classes, attributes, CSS-style selector path, first 200 characters of visible text, size and position, six computed styles: color, background color, font size, font family, display, and position; component name and component stack in React, Vue, and Svelte apps), and a screenshot cropped to the element or marked area.
- Canvas tabs keep the older pen-icon **Design Mode** toggle: notes go straight to the chat, **Batch edits** does not apply, and in-place text editing is unavailable.
- The source recommends a fast model strong at interface work and links Composer 2.5 (cursor.com/blog/composer-2-5); the source text still contains Cursor names and URLs.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/design-mode (retrieved 2026-12-07)

## Related

- [Agents Window](./agents-window.md)
- [Browser](./browser.md)
- [Canvas](./canvas.md)
