---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# Layout, tabs and windows

Open, close and size panels, open drafts and settings, and control the tab strip of the window.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/workbench/init.js

```js
function openTerminal(sessionId) {
    const pty = terminalFor(sessionId, "");
    const ids = openTerminals.Get(sessionId).slice();
    ids.push(pty.Id);
    openTerminals.Set(sessionId, ids);
    Layout.OpenPanel("shell", { sessionId, instance: pty.Id });
    return pty;
}
```

## Options / Props

### Layout service

Panels, settings and drafts in this window. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.OpenPanel` | `(panelId: string, options?: OpenPanelOptions) => void` | Opens or selects one of this plugin's panels, or another plugin's via `<pluginId>:<panelId>`. |
| `.TogglePanel` | `(panelId: string, options?: OpenPanelOptions) => void` | Opens a panel, or closes it when it shows. Accepts own `panelId` or `<pluginId>:<panelId>`. |
| `.ClosePanel` | `(panelId: string, options?: OpenPanelOptions) => void` | Closes a panel's tab. Accepts own `panelId` or `<pluginId>:<panelId>`. |
| `.HidePanel` | `(panelId: string, options?: OpenPanelOptions) => void` | Hides the side or bottom panel region showing `panelId` without closing its tab. Since 1.15. |
| `.PanelState` | `(panelId: string, sessionId?: string) => PanelState` | Where a panel is in a session. Defaults to the routed session. Accepts own `panelId` or `<pluginId>:<panelId>`. |
| `.SideWidth` | `() => number` | The side panel region's current width in logical points. Since 1.15. |
| `.ResizeSide` | `(width: number) => void` | Resizes the side panel region to `width` in logical points (clamped to valid panel width bounds). Since 1.15. |
| `.SetPanelCompact` | `(panelId: string, compact: boolean) => void` | Toggles a transient compact (tape) size override for one of the caller plugin's own panels in the routed session without modifying saved panel dimensions or shrinking sibling tabs. Cross-plugin panel keys are ignored. Since 1.16. |
| `.StoredPanels` | `(sessionId?: string) => string[]` | Lists stored panel tab keys (`<plugin>:<tab>`) for the session. Defaults to the routed session. Since 1.15. |
| `.ScrollGet` | `(key: string) => number \| null` | Returns the in-memory per-window scroll offset stored under `key` (not persisted across app restarts), or `null \| undefined` if unset. Since 1.15. |
| `.ScrollSet` | `(key: string, offset: number) => void` | Stores an in-memory per-window scroll offset `offset` (>= 0) under `key` (not persisted across app restarts). Since 1.15. |
| `.OpenSettings` | `(pageId?: string) => void` | Opens Settings at one of this plugin's pages, or at the top. |
| `.NewDraft` | `(directory: string, prompt?: string) => void` | Opens a new session's draft in a folder, with a prompt typed in. |
| `.OpenDraft` | `(spec: DraftSpec) => void` | Opens a new session's draft in a folder on a listed server, with a prompt typed in. Does nothing while the server is not listed. |
| `.OpenProject` | `(serverKey: string, title?: string) => void` | Asks for a folder on a server and opens a draft there, as Add project does: the system's folder picker for this machine's server, the server's own folder browser for another. A server that is not listed yet (one the plugin just started) gets 30 seconds to be listed; a newer request replaces a waiting one. |
| `.Narrow` | `() => boolean` | The window is narrow-screen sized. |
| `.PanelSidebar` | `() => PanelSidebarInfo` | The file sidebar `ui.panelSidebar` draws. |
| `.TogglePanelSidebar` | `() => void` | Shows or hides it. |
| `.MovePanelSidebar` | `(side: PanelSidebarSide) => void` | Puts it on an edge of the panel, for every side panel. Since 1.9. |
| `.OpenDrawerView` | `(title: string, data?: Record<string, any>) => void` | From a `drawer` kind panel's view in a narrow window's More drawer: shows a nested view in the drawer in its place (Desktop's `useDrawer().open`), with a back button named after the panel's view. The panel's render draws it, with `props.drawer` set to `data`. Does nothing elsewhere. |
| `.RegionOpen` | `(sessionId?: string) => boolean` | A session's side region is open. Defaults to the routed session. |
| `.RegionFocused` | `() => boolean` | The side region has the keyboard: the last focus, click or key was in it, as Desktop's side focus reads (`#review-panel[data-focused]`). Read it when a command runs: Desktop's Open browser shortcut focuses the new tab's address only from inside the region. |
| `.Focus` | `(key: string) => void` | Moves the keyboard to the element with `key`, or to its first focusable control, and draws its focus ring: where a shortcut leaves the keyboard. Official's Toggle browser toolbar shortcut leaves it on the Options button. Since 1.7. |

### OpenPanelOptions

How to open a panel tab.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string \| undefined` | The session. Defaults to the routed session. |
| `instance` | `string \| undefined` | The tab of an instance panel. |
| `background` | `boolean \| undefined` | Opens the tab without selecting it or switching the narrow-screen view. |
| `transition` | `Transition \| undefined` | How the side region opens. |
| `mode` | `OpenPanelMode \| undefined` | How to place or activate the panel tab (`open`, `preview`, `append`, or `select`). Since 1.15. |
| `pane` | `ResolvedPanelPane \| undefined` | Optional physical pane preference when opening a closed panel tab (`side`, `split`, or `bottom`). Since 1.16. |

### PanelState

Where a plugin's panel tab is in a session.

| Value | Meaning |
| --- | --- |
| `"closed"` | Not in the session's tab strip. |
| `"listed"` | In the strip, not selected. |
| `"selected"` | Selected in its pane, with the side region hidden. |
| `"visible"` | Selected, with the side region on screen. |

### DraftSpec

A new session's draft, opened with `Layout.OpenDraft`.

| Field | Type | Description |
| --- | --- | --- |
| `serverKey` | `string \| undefined` | The server it runs on: a `ServerInfo.key`. Defaults to the server this window works with. |
| `directory` | `string` | Its workspace folder on that server. |
| `prompt` | `string \| undefined` | Text typed into its composer. |

### Tabs service

This window's open session and draft tabs across all connected servers. Halves: window. Since 1.14.

| Member | Type | Description |
| --- | --- | --- |
| `.List` | `() => TabInfo[]` | All open tabs in strip order. Since 1.14. |
| `.Open` | `(spec?: TabOpenSpec) => string \| null` | Opens or focuses a session or draft tab on any connected server, returning its tab id or `null \| undefined`. Since 1.14. |
| `.Focus` | `(tabId: string) => void` | Focuses the tab with `tabId`. Since 1.14. |
| `.Close` | `(tabId: string) => void` | Closes the tab with `tabId`. Since 1.14. |
| `.Move` | `(tabId: string, index: number) => void` | Moves the tab with `tabId` to position `index`, from 1. Since 1.14. |
| `.Changed` | `Signal<[]>` | Fires when the tab list, order, titles, or active tab changes. Since 1.14. |

### TabInfo

A window tab (session or draft).

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | The tab's unique id in this window. Since 1.14. |
| `kind` | `TabKind` | Whether the tab holds a session or a draft. Since 1.14. |
| `title` | `string` | Its display title. Since 1.14. |
| `server` | `string` | The server key (`ServerInfo.key`, `local` for the app's own server). Since 1.14. |
| `directory` | `string` | Its workspace folder. Since 1.14. |
| `sessionId` | `string \| undefined` | The session id, or `null \| undefined` for a draft tab. Since 1.14. |
| `active` | `boolean` | Whether this tab is currently active in the window. Since 1.14. |

### TabOpenSpec

Which session or draft tab to open with `Tabs.Open`.

| Field | Type | Description |
| --- | --- | --- |
| `server` | `string \| undefined` | Target server key (`ServerInfo.key`, `local` for the app's own server). Defaults to the window's current server. Since 1.14. |
| `sessionId` | `string \| undefined` | Session id to open or focus. When omitted, opens a new draft tab. Since 1.14. |
| `directory` | `string \| undefined` | Workspace folder for a new draft tab. Since 1.14. |
| `focus` | `boolean \| undefined` | Whether to focus the opened tab. Defaults to true. Since 1.14. |

### Windows service

Floating and auxiliary Rune windows contributed by this plugin through `ctx.AddWindow`. Halves: window. Since 1.14. Requires capability: `"windows"`. Desktop only.

| Member | Type | Description |
| --- | --- | --- |
| `.Open` | `(id: string, opts?: WindowOpenOptions) => void` | Opens (or focuses and updates) this plugin's contributed window `id`. |
| `.Close` | `(id: string) => void` | Closes this plugin's auxiliary window `id`. |
| `.IsOpen` | `(id: string) => boolean` | Whether this plugin's auxiliary window `id` is currently open. |
| `.SetTitle` | `(id: string, title: string) => void` | Updates the title of this plugin's auxiliary window `id`. |
| `.SetAlwaysOnTop` | `(id: string, alwaysOnTop: boolean) => void` | Updates whether this plugin's auxiliary window `id` stays above normal windows. |
| `.Focus` | `(id: string) => void` | Brings this plugin's open auxiliary window `id` to the front. |
| `.List` | `() => WindowInfo[]` | Every window contributed by this plugin, with its current title, open state and focus state. |
| `.Displays` | `() => DisplayInfo[]` | Returns geometry, work area, and scale factor for every connected OS display. Since 1.22. |
| `.ParentBounds` | `() => WindowBounds \| null` | Returns the owning parent window's current outer position and content size, or `null \| undefined` when unavailable. Since 1.22. |
| `.Changed` | `Signal<[string]>` | Fires with a window's id when its open, title, always-on-top or focus state changes. |

### WindowSpec

A floating or auxiliary Rune window contributed with `ctx.AddWindow`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Window id within the plugin. |
| `title` | `string` | Initial window title and accessible name. |
| `width` | `number` | Initial logical content width in points. |
| `height` | `number` | Initial logical content height in points. |
| `minWidth` | `number \| undefined` | Minimum logical content width in points. |
| `minHeight` | `number \| undefined` | Minimum logical content height in points. |
| `resizable` | `boolean \| undefined` | Whether the user can resize the window. Defaults to `true`. |
| `alwaysOnTop` | `boolean \| undefined` | Keep the window above normal windows. Defaults to `false`. |
| `frameless` | `boolean \| undefined` | Borderless window without OS titlebar chrome. Defaults to `false`. |
| `transparent` | `boolean \| undefined` | Transparent window background for HUDs and floating islands. Defaults to `false`. |
| `clickThrough` | `boolean \| undefined` | Passes pointer events through the window to windows underneath (passive HUD overlays). Defaults to `false`. Since 1.15. |
| `render` | `(view: View, props: WindowProps) => UiNode \| null \| undefined` | Draws the auxiliary window's content. |
| `onClose` | `(() => void) \| undefined` | Runs when the auxiliary window closes. |

## Notes

- The `Terminal` service that the snippet calls needs the `terminal` capability in `plugin.toml`. The official sample targets contract 1.0 and declares none; see [Capabilities](./capabilities.md).
- `AddWindow` and `Windows` need the `windows` capability.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Panel](./panel.md)
- [Host services](./host-apis.md)
