---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# Command

Add a command to the palette, with an optional keybind and slash command, and run commands by id.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/session-stats/init.js

```js
ctx.AddCommand({
    id: "open",
    title: "Session stats: Toggle panel",
    description: "Show token usage, spend and recent tool calls",
    keywords: "tokens cost tools usage stats",
    section: "session",
    bind: "mod+shift+s",
    slash: { name: "stats" },
    requiresSession: true,
    run: () => {
        Layout.TogglePanel("main", { transition: "default" });
    },
});
```

Run one of the app's commands:

Snippet taken from https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands

```ts
const Theme = ctx.GetService("Theme")
const Sessions = ctx.GetService("Sessions")
const Commands = ctx.GetService("Commands")

Theme.SetScheme("dark")
Sessions.SetOwner(sessionId, { badge: "Acme", hideFromList: false })
Commands.Run("settings")
```

For `Commands.Run`, unprivileged plugins can pass `input` only to their own commands. Host calls reject `input`. The
four mutating host commands (`session.undo`, `session.redo`, `session.compact`, and `prompt.stop`) require
`server-write`. Thirty-nine navigation, picker, and drawer commands run without extra capabilities.

## Options / Props

### CommandSpec

A command in the palette, with an optional keybind and slash command. Published as `<plugin>.<id>`. Desktop's plugin API calls it `Command`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `title` | `string` | The palette label. |
| `description` | `string \| undefined` | The palette's second line. |
| `keywords` | `string \| undefined` | More words the palette matches, separated by spaces. |
| `group` | `string \| undefined` | The palette category. |
| `order` | `number \| undefined` | Palette order, ascending. Commands without an order are listed after ordered commands. Since 1.5. |
| `section` | `CommandSection \| undefined` | The Settings › Shortcuts section. Defaults to `general`. |
| `bind` | `string \| undefined` | The default keybind, such as `"mod+shift+t"`. |
| `follows` | `string \| undefined` | The id of the command whose keybind this one shares, such as `"tab.close"`: Settings > Shortcuts lists that one and leaves this one out, unless the user has bound this one itself (Desktop's `follows`). Since 1.7. |
| `slash` | `CommandSlash \| undefined` | Also offers it as a slash command. |
| `hidden` | `boolean \| (() => boolean) \| undefined` | Keeps it out of the palette. The keybind still works. A function makes it reactive: the host calls it as it lists commands, and again only once something it read changes. Keep it cheap and synchronous. |
| `suggested` | `boolean \| undefined` | Also lists it under Suggested. |
| `featured` | `boolean \| undefined` | Lists it when the palette opens without a query. |
| `enabled` | `boolean \| (() => boolean) \| undefined` | False takes it out of the palette and the slash list and turns its keybind off, and `Commands.Run` declines it. Defaults to true. A function makes it reactive, as Desktop's command accessor is: the host calls it as it lists commands or matches a key, and again only once something it read changes (`Layout.Narrow`, the routed session, a store value). Keep it cheap and synchronous. |
| `editable` | `boolean \| undefined` | The keybind also fires while a text field has focus. |
| `requiresSession` | `boolean \| undefined` | Offered only while a session is open. |
| `run` | `(input?: string) => any` | Runs it (may be `async`). `input` is the slash command's arguments. Return `false` synchronously to decline the key, so it reaches its target; any other return handles it. |

### CommandSlash

A command's slash form in the composer.

| Field | Type | Description |
| --- | --- | --- |
| `name` | `string` | The name after the slash, such as `open` for `/open`. |
| `arguments` | `boolean \| undefined` | The text after the name goes to `run`. |
| `after` | `string \| undefined` | Lists the entry right after the slash entry with this name. |

### CommandSection

The section of Settings › Shortcuts that lists a command.

| Value | Meaning |
| --- | --- |
| `"general"` | App-wide commands. |
| `"session"` | Commands on the current session. |
| `"navigation"` | Moving between views and tabs. |
| `"model"` | Model and agent choice. |
| `"terminal"` | The terminal. |
| `"prompt"` | The composer. |

### Commands service

Published commands, as the palette runs them. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.Run` | `(commandId: string, input?: string) => boolean` | Runs a command by id: `<plugin>.<id>` or one of the app's. False when it is unknown or disabled. Unprivileged (`User`/`Package`) plugins may pass `input` only to their own commands; host calls disallow `input` and allow non-destructive UI/navigation commands without extra capabilities, while `session.undo`, `session.redo`, `session.compact`, and `prompt.stop` require `server-write`. |
| `.Keybind` | `(commandId: string) => string \| null` | A command's effective keybind. |

## Notes

- The host publishes a command as `<plugin id>.<command id>`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode commands and keybinds are distinct from Claude Code commands and keybindings (anthropic-claude-code / anthropic-claude-code-extend).

## Related

- [Contributions](./registries.md)
- [Capabilities](./capabilities.md)
- [Layout, tabs and windows](./layout.md)
