---
source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands
---

# Host services

`ctx.GetService("Name")` returns a typed host service. This page lists the contexts, the globals, and where each service is described.

## Signature / Usage

Other host services cover remote workspace reads, binary processes, image updates, audio, windows, themes, routes,
session ownership, the composer, and running app commands.

```ts
const Theme = ctx.GetService("Theme")
const Sessions = ctx.GetService("Sessions")
const Commands = ctx.GetService("Commands")

Theme.SetScheme("dark")
Sessions.SetOwner(sessionId, { badge: "Acme", hideFromList: false })
Commands.Run("settings")
```

| Service | What to know |
| --- | --- |
| `Workspace` | On remote servers and `wasm32`, reads fall back to `/api/fs/*`, where `size` and `modified` are `0` |
| `Process` | Pass `{ encoding: "bytes" }` for binary streams, with `WriteBytes` and `OutputBytes` on the handle |
| `Images` | `UpdateEncodedAsync` decodes PNG, JPEG, or WebP off the UI thread; `UpdateRgbaRect` patches a rect and resubmits the full frame |
| `Audio` | `SetVolume` adjusts gain on the plugin's active clip |
| `System`, `Windows` | `System.ClipboardTextAsync` (`clipboard-read`); `Windows.Displays` and `Windows.ParentBounds` |
| `Theme`, `App` | `Theme.Scheme`, `Theme.SetScheme`, `App.Route`, and `App.RouteChanged` |
| `Sessions` | `SetOwner` renders `hideFromList` and `badge` (`icon` is stored for future support) |
| `Composer` | `IsEmpty`, `Directory`, `Agent`, `SetAgent`, `Selection`, `SetSelection`, `RevealCaret`, and `Submitted` (including `queue-first`) |

For `Commands.Run`, unprivileged plugins can pass `input` only to their own commands. Host calls reject `input`. The
four mutating host commands (`session.undo`, `session.redo`, `session.compact`, and `prompt.stop`) require
`server-write`. Thirty-nine navigation, picker, and drawer commands run without extra capabilities.

## Options / Props

### The `@opencode/plugin` module

| Member | Type | Description |
| --- | --- | --- |
| `.contract` | `string` | The contract version the host implements, such as `"1.0"`. |
| `.defineWindow` | `(setup: (ctx: WindowContext) => void) => PluginHalf` | Defines the window half: `setup` runs once per window. Export the result from `init.js` (`module.exports = plugin.defineWindow(...)`). |
| `.defineApp` | `(setup: (ctx: AppContext) => void) => PluginHalf` | Defines the app half: `setup` runs once per process, before any window half. Export the result from `app.js` (`module.exports = plugin.defineApp(...)`). |

### The `task` global

Cooperative scheduling on the host's frame clock. Waiting costs no CPU.

| Member | Type | Description |
| --- | --- | --- |
| `.spawn` | `<A extends unknown[], R = unknown>(callback: (...args: A) => R, ...args: A) => TaskHandle` | Runs a function now (catching synchronous and Promise errors). |
| `.defer` | `<A extends unknown[], R = unknown>(callback: (...args: A) => R, ...args: A) => TaskHandle` | Runs a function at the end of the current handler or event batch, before the frame commits. |
| `.delay` | `<A extends unknown[], R = unknown>(seconds: number, callback: (...args: A) => R, ...args: A) => TaskHandle` | Runs a function after `seconds`. |
| `.wait` | `(seconds?: number) => Promise<number>` | Resolves after `seconds`, or on the next frame without it. Returns the seconds that passed. Not allowed in a render. Async (`Promise`). |
| `.cancel` | `(handle: TaskHandle) => void` | Cancels a scheduled or waiting task and its pending request. |

### WindowContext

| Member | Type | Description |
| --- | --- | --- |
| `id` | `string` | The plugin's id. |
| `half` | `Half` | Which half this is. |
| `contract` | `string` | The contract version the host implements, such as `"1.0"`. |
| `options` | `Readonly<Record<string, unknown>>` | Read-only user-configured options for this plugin from `opencode.json` or package configuration. |
| `CreateSignal` | `<T extends unknown[] = []>() => ScriptSignal<T>` | A signal this plugin fires itself. |
| `CreateEditor` | `(initial?: string) => Editor` | A host-owned text field's content. The n-th editor a setup creates is the same field after a hot reload. |
| `BindHotState` | `(save: () => any, load: (state: any) => void) => void` | Carries plain data across a hot reload: the host calls `save` on the old code and `load` on the new. |
| `services` | `WindowServices` | Lazy host services map for destructuring (`const { Server, I18n } = ctx.services`). |
| `GetService` | `(name) => <Name>Service` | One of: `Sessions`, `Models`, `Server`, `Servers`, `Http`, `Process`, `Store`, `Contracts`, `Console`, `Toast`, `Popover`, `Dialog`, `Tabs`, `Menu`, `Layout`, `Links`, `Commands`, `Theme`, `App`, `System`, `Notifications`, `Workspace`, `Diff`, `Terminal`, `Browser`, `Composer`, `Office`, `Updater`, `Diagnostics`, `Power`, `Qr`, `Images`, `Video`, `Audio`, `I18n`, `WebSocket`, `Plugins`, `Embeds`, `Windows`, `Timeline`, `Comments`, `Shaders`, `Secrets`. |
| `AddCommand` | `(spec: CommandSpec) => Contribution` | Adds a command to the palette, its keybind and its slash command. |
| `AddPanel` | `(spec: PanelSpec) => Contribution` | Adds a panel: tabs in the session's side region. |
| `AddSetting` | `(spec: SettingSpec) => Contribution` | Adds a row to Settings › Plugins. |
| `AddSettingsPage` | `(spec: SettingsPageSpec) => Contribution` | Adds a settings page, or a section on a host page. |
| `AddMenuItem` | `(spec: MenuItemSpec) => Contribution` | Adds an item to a host menu. |
| `AddLinkHandler` | `(spec: LinkHandlerSpec) => Contribution` | Opens local links it matches. |
| `AddTitlebarItem` | `(spec: TitlebarItemSpec) => Contribution` | Adds a pill at the titlebar's end. |
| `AddComposerPill` | `(spec: ComposerPillSpec) => Contribution` | Adds a pill above the session composer. |
| `AddCodeBlock` | `(spec: CodeBlockSpec) => Contribution` | Renders fenced code blocks of some languages. |
| `AddCodeBlockAction` | `(spec: CodeBlockActionSpec) => Contribution` | Adds a button beside code blocks' Copy button. |
| `AddSlot` | `(spec: SlotSpec) => Contribution` | Fills one of the shell's slots. |
| `AddTheme` | `(spec: ThemeSpec) => Contribution` | Adds a color theme. |
| `AddFileViewer` | `(spec: FileViewerSpec) => Contribution` | Shows files with some extensions. |
| `AddServerSource` | `(spec: ServerSourceSpec) => ServerSource` | Adds a source of servers. Add it in the app half so every window shares one list. Requires capability: `"servers"`. |
| `AddDialog` | `(spec: DialogSpec) => Contribution` | Adds a modal dialog, opened with `Dialog.Open`. |
| `AddPopover` | `(spec: PopoverSpec) => Contribution` | Adds popover content, opened with `Popover.Open` or `ui.flyoutRow`. |
| `AddMcpTool` | `(spec: McpToolSpec) => Contribution` | Adds a tool to the app's client MCP server. |
| `AddWindow` | `(spec: WindowSpec) => Contribution` | Adds a floating or auxiliary Rune window, opened and managed through the `Windows` service. Requires capability: `"windows"`. |
| `AddMentionProvider` | `(spec: MentionProviderSpec) => Contribution` | Adds a custom `@` mention provider to the composer. |
| `Disposing` | `Signal<[DisposeReason]>` | Fires as the half goes away with the reason (`"quit"`, `"reload"`, `"disable"`, or `"window-close"`). Existing 0-argument listeners ignore the argument. The host disconnects every connection afterwards. |
| `FocusChanged` | `Signal<[boolean]>` | Fires as the window gains or loses focus. |

### AppContext

| Member | Type | Description |
| --- | --- | --- |
| `id` | `string` | The plugin's id. |
| `half` | `Half` | Which half this is. |
| `contract` | `string` | The contract version the host implements, such as `"1.0"`. |
| `options` | `Readonly<Record<string, unknown>>` | Read-only user-configured options for this plugin from `opencode.json` or package configuration. |
| `CreateSignal` | `<T extends unknown[] = []>() => ScriptSignal<T>` | A signal this plugin fires itself. |
| `BindHotState` | `(save: () => any, load: (state: any) => void) => void` | Carries plain data across a hot reload: the host calls `save` on the old code and `load` on the new. |
| `services` | `AppServices` | Lazy host services map for destructuring (`const { Server, I18n } = ctx.services`). |
| `GetService` | `(name) => <Name>Service` | One of: `Sessions`, `Models`, `Server`, `Servers`, `Http`, `Process`, `Store`, `Contracts`, `Console`, `Toast`, `Theme`, `App`, `System`, `Notifications`, `Workspace`, `Terminal`, `Updater`, `Diagnostics`, `Power`, `Qr`, `Askpass`, `I18n`, `WebSocket`, `Plugins`, `Secrets`. |
| `AddMenubarItem` | `(spec: MenubarItemSpec) => Contribution` | Adds an item to the app menu bar. |
| `AddServerSource` | `(spec: ServerSourceSpec) => ServerSource` | Adds a source of servers. Add it in the app half so every window shares one list. Requires capability: `"servers"`. |
| `AddMcpTool` | `(spec: McpToolSpec) => Contribution` | Adds a tool to the app's client MCP server. |
| `Disposing` | `Signal<[DisposeReason]>` | Fires as the half goes away with the reason (`"quit"`, `"reload"`, `"disable"`, or `"window-close"`). Existing 0-argument listeners ignore the argument. The host disconnects every connection afterwards. |

## Notes

- Pass only trusted URLs, paths and commands to services such as `System`, `Process` and `Workspace`. Validate strings taken from messages or other external input first.
- `Office`, `Updater`, `Diagnostics`, `Power`, `Qr`, `Askpass`, `Images`, `Video`, `Audio`, `Console` and `Plugins` have their member tables only in the plugin API reference. `Updater`, `Plugins.UpdateAsync` and `Plugins.CheckUpdatesAsync` are for bundled plugins only.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Layout, tabs and windows](./layout.md)
- [Server requests and events](./servers-events.md)
- [Sessions](./sessions-screen.md)
- [ComposerPill and Composer](./composer-pill.md)
- [Dialogs, popovers and menus](./dialogs.md)
- [App, system and processes](./system-environment.md)
- [Commands](./command.md)
- [Theme](./theme.md)
