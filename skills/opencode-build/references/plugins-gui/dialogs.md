---
source: https://opencode.ai/docs/build/plugins/gui/#modal-dialog-pattern
---

# Dialogs, popovers and menus

Open modal dialogs, host prompts, popovers and menus.

## Signature / Usage

Register a dialog, then open it with `Dialog.Open("add")`:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/init.js

```js
ctx.AddDialog({
    id: "add",
    title: "Add WSL server",
    size: "normal",
    render: (view) =>
        view.Memo("add", distro.Version(), () =>
            ui.col({ gap: 12, w: "full" }, [
                ui.text("Starts OpenCode inside a WSL distro and adds it to your servers.", {
                    color: "text-weak",
                    wrap: true,
                }),
                ui.field({
                    key: "wsl-distro",
                    editor: distro,
                    placeholder: "Ubuntu",
                    onSubmit: view.Handler(add),
                }),
                ui.row({ w: "full", gap: 8, justify: "end" }, [
                    ui.button({
                        text: "Cancel",
                        variant: "ghost",
                        onPress: view.Handler(() => {
                            Dialog.Close();
                        }),
                    }),
                    ui.button({
                        text: "Add",
                        variant: "primary",
                        disabled: distro.Text().length === 0,
                        onPress: view.Handler(add),
                    }),
                ]),
            ])
        ),
});
```

### Modal dialog pattern

When a dialog fetches async data, store its state in one object with an incrementing `attempt` counter so late responses
do not overwrite newer ones.

```ts
const Server = ctx.GetService("Server")
const I18n = ctx.GetService("I18n")
const changed = ctx.CreateSignal()
let state = { tag: "idle", attempt: 0, items: [] as string[], error: "" }

I18n.Changed.Connect(() => changed.Fire())

function load(query: string) {
  const attempt = state.attempt + 1
  if (!Server.IsLive()) {
    state = { tag: "error", attempt, items: [], error: "Server offline" }
    changed.Fire()
    return
  }
  state = { tag: "loading", attempt, items: state.items, error: "" }
  changed.Fire()
  task.spawn(async () => {
    const res = await Server.RequestAsync("GET", `/api/find?q=${encodeURIComponent(query)}`)
    if (state.attempt !== attempt) return
    state = res.ok
      ? { tag: "ready", attempt, items: res.json ?? [], error: "" }
      : { tag: "error", attempt, items: [], error: res.error ?? "Request failed" }
    changed.Fire()
  })
}
```

Register the dialog with `ctx.AddDialog`, open it with `Dialog.Open`, and set `focusReturn` on the root `ui.frame` so
closing moves focus back to the trigger.

### Overlays

`Popover.Open` can anchor at `{ x, y, offset }` without an `anchorKey`. `Menu.OpenAsync` accepts `icon`, `shortcut` (or
`keys`), `keybind`, `detail`, `checked`, `danger`, and nested submenus.

```ts
const Popover = ctx.GetService("Popover")
const Menu = ctx.GetService("Menu")

Popover.Open({ id: "quick-info", x: 180, y: 96, offset: 6 })
const picked = await Menu.OpenAsync({
  x: 180,
  y: 96,
  items: [{ id: "refresh", title: "Refresh", icon: "refresh", shortcut: "R" }],
})
```

## Options / Props

### Dialog service

This plugin's modal dialogs and host prompt helpers. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.Open` | `(id: string, data?: Record<string, any>) => void` | Opens a dialog, closing any other of this plugin's. |
| `.Close` | `() => void` | Closes this plugin's open dialog. |
| `.IsOpen` | `(id: string) => boolean` | Whether a dialog is open. |
| `.AnyOpen` | `() => boolean` | Whether any modal dialog (host or plugin) is currently open. Since 1.15. |
| `.ConfirmAsync` | `(opts: DialogConfirmSpec) => Promise<boolean>` | Opens a confirmation dialog and resolves with true when confirmed or false when cancelled/dismissed. Async (`Promise`). Since 1.14. |
| `.AlertAsync` | `(opts: DialogAlertSpec) => Promise<void>` | Opens an alert dialog and resolves when dismissed. Async (`Promise`). Since 1.14. |
| `.PromptAsync` | `(opts: DialogPromptSpec) => Promise<string \| null>` | Opens a text prompt dialog and resolves with the entered text when submitted or `null \| undefined` when cancelled. Async (`Promise`). Since 1.14. |
| `.SelectAsync` | `(opts: DialogSelectSpec) => Promise<string \| null>` | Opens a selection dialog and resolves with the chosen option's value or `null \| undefined` when cancelled. Async (`Promise`). Since 1.14. |

### DialogSpec

A modal dialog, opened with `Dialog.Open`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `title` | `string \| undefined` | Its heading and accessible name. |
| `size` | `DialogSize \| undefined` | Its size preset. |
| `layer` | `DialogLayer \| undefined` | Which modal overlay layer the dialog draws in (`"standard"` beneath elevated recovery/server dialogs, or `"elevated"` above them). Defaults to `"elevated"`. Since 1.5. |
| `radius` | `number \| undefined` | Corner radius in points. Defaults to 6 for `normal` dialogs and 12 for `tall`, `large` and `x-large`. Since 1.5. |
| `hideScrollbar` | `boolean \| undefined` | Hides the scroll bar when a `normal` dialog's content overflows, as Desktop's `dialog-content` does. Defaults to false. Since 1.5. |
| `render` | `(view: View, props: DialogProps) => UiNode \| null \| undefined` | Draws its body inside the host's dialog frame: Desktop's dialog with the overlay elevation. A normal one is as tall as its content on layer-01 with 6-point corners; a tall one is as tall as its content up to its size's height on bg-base with 12-point corners, and what in it may shrink (`shrink: true`, `minH: 0`) gives way once it is that tall; a large or x-large one is its size's height on bg-base with 12-point corners, so its body can fill it (`h: "full"`). |
| `onDismiss` | `(() => void) \| undefined` | Runs when Esc or a click outside closes it. |

### DialogConfirmSpec

Options for `Dialog.ConfirmAsync`.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `string` | The dialog heading. Since 1.14. |
| `body` | `string \| undefined` | Optional body text. Since 1.14. |
| `confirmLabel` | `string \| undefined` | Label for the confirm button. Defaults to Confirm. Since 1.14. |
| `cancelLabel` | `string \| undefined` | Label for the cancel button. Defaults to Cancel. Since 1.14. |
| `destructive` | `boolean \| undefined` | Styles the confirm button as destructive. Since 1.14. |

### DialogAlertSpec

Options for `Dialog.AlertAsync`.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `string` | The dialog heading. Since 1.14. |
| `body` | `string \| undefined` | Optional body text. Since 1.14. |
| `okLabel` | `string \| undefined` | Label for the acknowledgement button. Defaults to OK. Since 1.14. |

### DialogPromptSpec

Options for `Dialog.PromptAsync`.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `string` | The dialog heading. Since 1.14. |
| `body` | `string \| undefined` | Optional body text. Since 1.14. |
| `initial` | `string \| undefined` | Initial text in the input field. Since 1.14. |
| `placeholder` | `string \| undefined` | Placeholder text when the field is empty. Since 1.14. |
| `confirmLabel` | `string \| undefined` | Label for the confirm button. Defaults to OK. Since 1.14. |
| `cancelLabel` | `string \| undefined` | Label for the cancel button. Defaults to Cancel. Since 1.14. |
| `secret` | `boolean \| undefined` | Masks entered characters for passwords, tokens, and secrets. Since 1.15. |

### DialogSelectSpec

Options for `Dialog.SelectAsync`.

| Field | Type | Description |
| --- | --- | --- |
| `title` | `string` | The dialog heading. Since 1.14. |
| `body` | `string \| undefined` | Optional body text. Since 1.14. |
| `options` | `DialogSelectOption[]` | The choices to present. Since 1.14. |
| `value` | `string \| undefined` | Initially selected option value. Since 1.14. |
| `placeholder` | `string \| undefined` | Optional filter input placeholder; shows a live search box above the options list when set. Since 1.15. |

### DialogSelectOption

One choice in `Dialog.SelectAsync`.

| Field | Type | Description |
| --- | --- | --- |
| `value` | `string` | The value returned when picked. Since 1.14. |
| `label` | `string` | The primary label. Since 1.14. |
| `description` | `string \| undefined` | Optional secondary description. Since 1.14. |
| `group` | `string \| undefined` | Optional group heading shown above contiguous options with the same group. Since 1.15. |

### Popover service

This plugin's popovers. The host places them, moves focus and closes them. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.Open` | `(spec: PopoverOpenSpec) => void` | Opens a popover beside an element, closing any other of this plugin's. |
| `.Toggle` | `(spec: PopoverOpenSpec) => void` | Opens it, or closes it when it is open. |
| `.Close` | `() => void` | Closes this plugin's open popover. |
| `.IsOpen` | `(id: string) => boolean` | Whether a popover is open. |

### PopoverSpec

Popover content, opened with `Popover.Open` or `ui.flyoutRow`. The host owns placement, focus and dismissal.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `title` | `string \| undefined` | Its heading and accessible name. |
| `width` | `number \| undefined` | Its width in points. |
| `render` | `(view: View, props: PopoverProps) => UiNode \| null \| undefined` | Draws its content. |

### PopoverOpenSpec

Where to open one of this plugin's popovers.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | The popover's id, from `ctx.AddPopover`. |
| `anchorKey` | `string \| undefined` | The `key` of the element it opens beside (optional when `x` and `y` are given). |
| `x` | `number \| undefined` | Viewport X coordinate in points when anchoring without `anchorKey`. Since 1.22. |
| `y` | `number \| undefined` | Viewport Y coordinate in points when anchoring without `anchorKey`. Since 1.22. |
| `offset` | `number \| undefined` | Cross-axis shift in points along the anchor edge. Since 1.22. |
| `triggerKey` | `string \| undefined` | The `key` of the button that opens it, which takes focus back when it closes (Kobalte's `onCloseAutoFocus`), however it was opened. Defaults to what had focus when it opened. |
| `side` | `Side \| undefined` | The anchor's side. Defaults to below. |
| `align` | `Align \| undefined` | Alignment along that side. Defaults to start. |
| `gap` | `number \| undefined` | Points between the anchor and the popover. |
| `data` | `Record<string, any> \| undefined` | Passed to the popover's render as `props.data`. |
| `transition` | `Transition \| undefined` | How it appears. |

### Menu service

The app's own menus. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.OpenAsync` | `(spec: MenuOpenSpec) => Promise<string \| null>` | Opens a menu beside an element or at window coordinates (with optional nested submenus) and resolves when it closes with the picked item's id, or `null \| undefined`. Async (`Promise`). |

### MenuOpenSpec

A menu to open beside an element or at window coordinates.

| Field | Type | Description |
| --- | --- | --- |
| `anchorKey` | `string \| undefined` | The `key` of the element it opens beside (optional when `x` and `y` are provided). |
| `x` | `number \| undefined` | Window X coordinate in logical points when opening at a point. Since 1.15. |
| `y` | `number \| undefined` | Window Y coordinate in logical points when opening at a point. Since 1.15. |
| `items` | `MenuEntry[]` | Its entries. |
| `label` | `string \| undefined` | Its accessible name. |
| `side` | `Side \| undefined` | The anchor's side. Defaults to below. |
| `align` | `Align \| undefined` | Alignment along that side. Defaults to start. |
| `minWidth` | `number \| undefined` | Its minimum width in points. |
| `width` | `number \| undefined` | Its width in points. |

### MenuEntry

One entry of a menu.

| Field | Type | Description |
| --- | --- | --- |
| `kind` | `MenuEntryKind \| undefined` | Defaults to `item`. |
| `id` | `string \| undefined` | An item's id, returned when the user picks it. |
| `title` | `string \| undefined` | An item's label, or a group's title. |
| `icon` | `IconName \| undefined` | An item's icon. |
| `detail` | `string \| undefined` | Muted text at an item's end. |
| `keybind` | `string \| undefined` | A published command id whose shortcut the item shows. |
| `keys` | `string \| undefined` | A literal shortcut the item shows, such as `"mod+plus"`, when no command has it. |
| `shortcut` | `string \| undefined` | Shortcut label or chord displayed as keycap chips (takes precedence over `keys`). Since 1.22. |
| `enabled` | `boolean \| undefined` | False shows the item disabled. Defaults to true. |
| `danger` | `boolean \| undefined` | A destructive item. |
| `checked` | `boolean \| undefined` | Shows a check mark. |
| `children` | `MenuEntry[] \| undefined` | Nested submenu entries opened beside this row. Since 1.15. |

## Notes

- The path `/api/find` in the official pattern is not an operation of the v2.6.7 HTTP API (the file search is `/api/fs/find`). Replace it with the endpoint you need.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#modal-dialog-pattern (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Menu items](./menu-item.md)
- [Server requests and events](./servers-events.md)
- [Toasts and notifications](./toasts.md)
