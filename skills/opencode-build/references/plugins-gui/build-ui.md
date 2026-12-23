---
source: https://opencode.ai/docs/build/plugins/gui/#build-ui
---

# Build UI

Build UI from `ui.*` nodes and return a fresh tree from every render.

## Signature / Usage

Build UI from `ui.*` nodes and return a fresh tree without mutating earlier ones. Read reactive host services before
calling `view.Memo`, and include those values in the memo version string so cached frames invalidate when they change.

```ts
const Commands = ctx.GetService("Commands")
const Server = ctx.GetService("Server")

render: (view, props) => {
  const live = Server.IsLive()
  return view.Memo("panel", `${props.sessionId}:${live}:${changed.Version()}`, () =>
    ui.col({ w: "full", pad: 16, gap: 12, fill: "bg-base" }, [
      ui.text("Context tokens", { size: 12, color: "text-weak" }),
      ui.button({
        text: "Compact",
        size: "small",
        disabled: !live,
        onPress: view.Handler(() => Commands.Run("session.compact")),
      }),
    ]),
  )
}
```

- Calling `Commands.Run("session.compact")` from a user or package plugin requires `capabilities = ["server-write"]`.
- Wrap each render in `view.Memo` with a key that changes only when the output should. An unchanged frame then skips
  JavaScript altogether.
- Use semantic color tokens such as `surface-1` or `status-danger` so your UI follows the theme. Keep `ui.hex("#RRGGBB")`
  for literal colors.
- Use `ui.virtualList` for long lists so only visible rows are built.

### Layout and borders

Borders on `ui.box`, `ui.row`, and `ui.col` paint inset over the fill and take no layout space. Switch to `ui.frame` when
a border or `borderSides` should occupy space, or when you need `stickyTop` (which falls back to an opaque `bg-base`
fill) or native `onFileDrop`.

```ts
ui.frame(
  { direction: "row", w: "full", px: 12, py: 8, fill: "surface-1", border: "border-weak", borderWidth: 1, stickyTop: 0 },
  [ui.text("Pinned header", { weight: "semibold" })],
)
```

### 2D vector graphics

`ui.canvas` draws lines, polylines, polygons, rounded rectangles, circles, arcs, and SVG paths directly on the GPU. It
supports gradients, dashes, pointer and scroll callbacks, and overlay children.

```ts
ui.canvas(
  {
    w: 120,
    h: 120,
    viewBox: [100, 100],
    shapes: [
      { kind: "circle", center: [50, 50], radius: 40, stroke: "border-weak", strokeWidth: 8 },
      { kind: "arc", center: [50, 50], radius: 40, startAngle: -1.57, endAngle: 2.1, stroke: "status-success", strokeWidth: 8, cap: "round" },
    ],
  },
  [ui.text("78%", { size: 16, weight: "semibold" })],
)
```

Each canvas is capped at 2,048 shapes, a 16,384-unit estimated complexity budget checked before emitting each shape, and
32 KiB per SVG `d` string.

## Options / Props

### View

What a render callback receives first. Render callbacks must be synchronous.

| Member | Type | Description |
| --- | --- | --- |
| `.dark` | `boolean` | True when the active color scheme is dark. Since 1.15. |
| `.reducedMotion` | `boolean` | True when reduced motion is enabled by system preference, app setting, or `--reduced-motion`. Since 1.14. |
| `.Memo` | `(key: string, version: MemoVersion, build: () => UiNode \| null \| undefined) => UiNode \| null` | Returns the subtree `build` returns, and calls `build` again only when `version` changes. An unchanged frame costs no script call. Keep `key` unique within the render. |
| `.Handler` | `(callback: UiHandler) => UiHandler` | Identity helper wrapping `callback` for an `on*` property. Plain JS functions may also be passed directly. The handler may be `async`, so it may `await` `Async` methods and `task.wait`. |

### UiFrameProps

`ui.frame` props: a layout container whose border takes layout space snapped to device pixels (`box-sizing: border-box`).

Also takes every field of `UiBoxProps`.

| Field | Type | Description |
| --- | --- | --- |
| `direction` | `UiDirection \| undefined` | Stack direction: `"col"` (default), `"row"` or `"box"`. |
| `borderSides` | `number[] \| undefined` | Per-side border widths in points: `{ top, right, bottom, left }`. Overrides `borderWidth`. |
| `focusReturn` | `string \| undefined` | The key of the element that takes focus when this frame leaves while focus is on it or inside it: one view of a popover handing focus to the control that leads back to it. That element, or its first focusable child; nothing happens when none shows. Since 1.7. |
| `focusGroup` | `boolean \| undefined` | One Tab stop for the focusable controls inside, which the arrow keys move between, as a roving `tabindex` does: Up and Down with `role` `list`, `listbox`, `menu` or `tree`, Left and Right as well otherwise. Home and End go to the ends; a `list` or `tree` stops at its ends, the others wrap. In a `list`, `listbox`, `menu`, `tree` or `tablist`, typing moves to the first control whose label starts with it. Space presses the focused control, and in a list Return does too. Since 1.7. |
| `keys` | `string[] \| undefined` | Keys or modifier chords `onKey` takes while focus is on the frame or inside it, outside a text field: unmodified keys (`Enter`, `Escape`, `ArrowUp`, `ArrowDown`, `ArrowLeft`, `ArrowRight`, `Home`, `End`, `PageUp`, `PageDown`, `Delete`, `Backspace`) or modified chords (`alt+ArrowUp`, `shift+ArrowLeft`, `mod+Enter`, etc.). A key it takes does nothing else there. Since 1.7. |
| `onKey` | `UiHandler \| undefined` | Runs as a key or chord `keys` names is pressed, with its name in `event.keyName`. Since 1.7. |
| `onContextMenu` | `UiHandler \| undefined` | Runs on secondary click (right-click) with window coordinates `{ x, y }`. Since 1.15. |
| `stickyTop` | `number \| undefined` | Pins this frame to the top of its scroll viewport at the given point inset. Applies an opaque `bg-base` fill when `bg` is omitted. Since 1.22. |
| `onFileDrop` | `UiHandler \| undefined` | Native desktop only: runs when external files are dropped onto this frame, delivering `{ paths, x, y }`. Since 1.22. |

### UiCanvasProps

`ui.canvas` props: GPU 2D vector canvas backed by `rune::shape::Shape`.

Also takes every field of `UiBoxProps`.

| Field | Type | Description |
| --- | --- | --- |
| `viewBox` | `number[] \| undefined` | Logical coordinate space `[width, height]` scaled to the element bounds. Since 1.22. |
| `shapes` | `CanvasOp[] \| undefined` | Declarative vector draw commands (capped at 2,048 ops and a 16,384-unit estimated complexity budget; paths cost `max(8, d.len / 8)` and arcs cost 32 units). Since 1.22. |
| `crisp` | `boolean \| undefined` | Disable polygon/path edge antialiasing when true. Since 1.22. |
| `onPointerDown` | `UiHandler \| undefined` | Fires on pointer press with normalized `{ x, y, nx, ny, inside, button, buttons, shift, ctrl, alt, meta, mod }`. Since 1.22. |
| `onPointerMove` | `UiHandler \| undefined` | Fires on pointer move with normalized coordinates. Since 1.22. |
| `onPointerUp` | `UiHandler \| undefined` | Fires on pointer release with normalized coordinates. Since 1.22. |
| `onScroll` | `UiHandler \| undefined` | Fires on wheel scroll with `{ x, y, nx, ny, inside, dx, dy, precise, ... }`. Since 1.22. |

### CanvasOp

One declarative vector draw command in `UiCanvasProps.shapes`.

| Field | Type | Description |
| --- | --- | --- |
| `kind` | `"line" \| "polyline" \| "polygon" \| "rect" \| "circle" \| "arc" \| "path"` | Primitive kind. |
| `from` | `number[] \| undefined` | `line`: start `[x, y]`. |
| `to` | `number[] \| undefined` | `line`: end `[x, y]`. |
| `points` | `number[][] \| undefined` | `polyline`/`polygon`: `[x, y][]` vertices. |
| `closed` | `boolean \| undefined` | `polyline`: close last vertex to first. |
| `rect` | `number[] \| undefined` | `rect`: `[x, y, width, height]`. |
| `radius` | `number \| number[] \| undefined` | `rect` corner radius (or 4-tuple) or `circle`/`arc` radius. |
| `center` | `number[] \| undefined` | `circle`/`arc`: center `[x, y]`. |
| `startAngle` | `number \| undefined` | `arc`: start angle in radians. |
| `endAngle` | `number \| undefined` | `arc`: end angle in radians. |
| `d` | `string \| undefined` | `path`: SVG path data string (capped at 32 KiB). |
| `fill` | `Color \| undefined` | Fill color. |
| `fillRule` | `CanvasFillRule \| undefined` | `path` fill rule. |
| `gradient` | `CanvasGradient \| undefined` | Gradient fill (takes precedence over `fill`). |
| `color` | `Color \| undefined` | `line`/`polyline` stroke color. |
| `width` | `number \| undefined` | `line`/`polyline` stroke width. |
| `stroke` | `Color \| undefined` | `polygon`/`rect`/`circle`/`arc`/`path` stroke color. |
| `strokeWidth` | `number \| undefined` | Stroke width for filled primitives. |
| `cap` | `CanvasCap \| undefined` | Stroke line cap. |
| `join` | `CanvasJoin \| undefined` | Stroke line join. |
| `miterLimit` | `number \| undefined` | Miter limit for `miter` joins. |
| `dash` | `number[] \| undefined` | Dash pattern array (up to 32 entries). |
| `dashOffset` | `number \| undefined` | Dash pattern phase offset. |

## Notes

- `changed` in the first example is a signal from `ctx.CreateSignal()`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#build-ui (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Widgets and native views](./ui-components.md)
- [Server requests and events](./servers-events.md)
- [Theme](./theme.md)
- [Shaders and filters](./shaders.md)
