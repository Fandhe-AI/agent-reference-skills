# Studio UI

Theatre.js Studio's editor interface, accessible during development. Provides panels for editing scene hierarchy, properties, and animations.

## Signature / Usage

The Studio is activated by calling `studio.initialize()` and can be toggled with `Alt/Option + \`.

```
┌──────────────────────────────────────────────────────┐
│  Global Toolbar                                       │
├──────────────┬───────────────────────────────────────┤
│              │                                       │
│  Outline     │  Details Panel                        │
│  Panel       │  (selected object's props)            │
│              │                                       │
├──────────────┴───────────────────────────────────────┤
│  Sequence Editor (Dope Sheet / Curve Editor)         │
└──────────────────────────────────────────────────────┘
```

### studio.ui API

```ts
studio.ui.hide()                                // Hide the Studio overlay
studio.ui.restore()                             // Show the Studio overlay
studio.ui.isHidden                              // boolean
studio.ui.renderToolset(toolsetId, domNode)     // Mount a toolbar into a DOM node
```

### Panels

#### Outline Panel
Displays the scene hierarchy: Projects → Sheets → Namespaces → Sheet Objects. Used to navigate and select items.

#### Details Panel
Shows all properties of the currently selected Sheet Object. Number props can be scrubbed by dragging (`Alt/Option + drag` for fine control).

#### Sequence Editor
Theatre.js' animation sequencer. Shows sequenced properties as keyframe tracks for the active Sheet Object.

- **Dope Sheet** (right section): Keyframe visualization and editing. Drag to select keyframes; right-click for context menu (copy, paste, delete).
- **Tween editor**: Click the connector between two keyframes to open the easing preset popover. Navigate presets with arrow keys; `Enter` to save, `Escape` to close without saving.
- **Multi-track curve editor**: Click the icon next to a track name to edit the speed curves of one or more tracks by their handles.

#### Global Toolbar
Buttons and switches registered by extensions. Provides access to extension-defined actions.

#### Extension Panes
Draggable, resizable windows opened by extensions via `studio.createPane()`. Can host custom HTML content and render toolsets via `studio.ui.renderToolset()`.

## Options / Props

`studio.ui`:

| Member | Type | Description |
|--------|------|-------------|
| `hide()` | `() => void` | Hide the Studio overlay |
| `restore()` | `() => void` | Show the Studio overlay |
| `isHidden` | `boolean` | Whether Studio is hidden |
| `renderToolset(toolsetId, domNode)` | `(toolsetId: string, htmlNode: HTMLElement) => () => void` | Mount a toolbar into a DOM node; returns a function |

## Notes

- The Studio only appears when `studio.initialize()` is called; it has no effect in production if the call is guarded
- `studio.ui.hide()` / `studio.ui.restore()` are useful for integrating with other overlays or entering a preview mode
- Source: https://www.theatrejs.com/docs/latest/manual/Studio (fetched 2026-12-24), https://www.theatrejs.com/docs/latest/manual/sequences, https://www.theatrejs.com/docs/latest/manual/keyboard-shortcuts and https://unpkg.com/@theatre/studio@0.7.2/dist/index.d.ts

## Related

- [studio.initialize](./studio-initialize.md)
- [Keyboard & Mouse Controls](./keyboard-mouse-controls.md)
- [Authoring Extensions](./authoring-extensions.md)
