---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# Contributions

Every `ctx.Add*` call adds one contribution and returns a handle.

## Signature / Usage

Call any of the 20 `ctx.Add*` methods during setup. Pass `alwaysInTitlebar: true` on a title bar item to keep it in the
top bar when the user switches to side tabs.

```ts
ctx.AddTitlebarItem({
  id: "open-btn",
  alwaysInTitlebar: true,
  show: () => ({ icon: "acme:logo", label: "Acme" }),
  run: () => Layout.OpenPanel("main"),
})
```

| Method | Half | Adds |
| --- | --- | --- |
| `AddCommand` | Window | A command, with an optional keybind and slash command |
| `AddPanel` | Window | A tab in a session's side region |
| `AddSetting` | Window | A single setting control |
| `AddSettingsPage` | Window | A page in Settings |
| `AddMenuItem` | Window | An item in an in-app menu |
| `AddMenubarItem` | App | An item in the native menu bar |
| `AddTitlebarItem` | Window | A title bar button |
| `AddComposerPill` | Window | A pill in the composer |
| `AddSlot` | Window | Content inside a named shell slot |
| `AddDialog` | Window | A modal dialog |
| `AddPopover` | Window | A popover |
| `AddWindow` | Window | An auxiliary window |
| `AddCodeBlock` | Window | A renderer for fenced code blocks |
| `AddCodeBlockAction` | Window | An action button on fenced code blocks |
| `AddFileViewer` | Window | A viewer for matching files |
| `AddLinkHandler` | Window | A handler for matching links |
| `AddTheme` | Window | A color theme |
| `AddServerSource` | Window, app | A source of OpenCode servers |
| `AddMcpTool` | Window, app | An MCP tool |
| `AddMentionProvider` | Window | A synchronous `@` mention provider |

`AddMentionProvider` runs synchronously across all registered providers with a combined cap of 32 items, a 500 ms
inter-callback budget, and a 500 ms context-keyed TTL cache.

## Options / Props

### Contribution

A contribution a plugin added. The host withdraws it when the plugin half goes away.

| Member | Type | Description |
| --- | --- | --- |
| `.Withdraw` | `() => void` | Removes the contribution now. |
| `.Refresh` | `() => void` | Asks the host to call the contribution's `show`, `list` or `render` again. |

### DisposeReason

Why a plugin half is being disposed (`ctx.Disposing`).

| Value | Meaning |
| --- | --- |
| `"quit"` | The application is quitting. Since 1.15. |
| `"reload"` | The plugin is reloading. Since 1.15. |
| `"disable"` | The plugin was disabled, put to sleep, or lost trust. Since 1.15. |
| `"window-close"` | The host window closed. Since 1.15. |

### McpToolSpec

A tool on the app's client MCP server, named `<plugin>_<name>`. Desktop's plugin API calls it `McpTool`.

| Field | Type | Description |
| --- | --- | --- |
| `name` | `string` | Its name within the plugin. |
| `description` | `string` | What it does, for the model. |
| `inputSchema` | `Record<string, any>` | Its arguments' JSON Schema. |
| `call` | `(args: Record<string, any>, context: McpCallContext) => any` | Runs it, as a task, and returns its result: a string, a plain object sent as JSON, or an `McpImage`. Throw an error to fail. It may be `async` (calling `...Async` methods with `await`): the call answers when it settles, or fails after 30 seconds. |

### McpCallContext

Where an MCP tool call comes from.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string` | The session whose agent called it. |
| `directory` | `string` | That session's workspace folder. |
| `targetSessionId` | `string` | The open or routed session in the window handling the call (an ancestor or sibling session when a subagent is not itself open). Since 1.21. |

### MentionProviderSpec

Custom `@` mention provider registered with `ctx.AddMentionProvider`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Provider id within the plugin. Since 1.22. |
| `label` | `string` | Human-readable provider label. Since 1.22. |
| `icon` | `IconName \| undefined` | Optional icon name. Since 1.22. |
| `prefix` | `string \| undefined` | Optional trigger prefix (e.g. `"pr:"`). Since 1.22. |
| `query` | `(text: string, context: MentionProviderContext) => MentionItem[]` | Synchronous callback returning matching items. Combined output is capped at 32 items aggregate across all providers, with a 500 ms inter-callback time budget and a 500 ms context-keyed TTL cache. Since 1.22. |

### MentionProviderContext

Context passed to `MentionProviderSpec.query`.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string \| undefined` | Active session id, if any. Since 1.22. |
| `directory` | `string \| undefined` | Active composer workspace directory, if any. Since 1.22. |

### MentionItem

One suggestion returned by `MentionProviderSpec.query`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Stable id within the provider. Since 1.22. |
| `label` | `string` | Primary display label. Since 1.22. |
| `description` | `string \| undefined` | Optional muted secondary detail. Since 1.22. |
| `text` | `string \| undefined` | Text inserted into the composer (defaults to `@<label>`). Since 1.22. |
| `note` | `string \| undefined` | Optional structured note automatically attached on selection. Since 1.22. |

## Notes

- Code blocks, links and file contents that reach `AddCodeBlock`, `AddCodeBlockAction`, `AddLinkHandler` and `AddFileViewer` can come from model output and are untrusted. Validate them, and ask the user to confirm before running a block or opening a link.
- Callbacks run on the UI thread. Render callbacks (`render`, `label`, `show`, `match`) must be synchronous; event and command handlers may be `async`.
- The host withdraws every contribution when the plugin half stops or reloads. Connect `ctx.Disposing` to release anything else.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Command](./command.md)
- [Panel](./panel.md)
- [Slot](./slot.md)
- [Menu items](./menu-item.md)
- [Dialogs, popovers and menus](./dialogs.md)
