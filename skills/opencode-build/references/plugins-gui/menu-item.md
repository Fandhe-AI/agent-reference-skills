---
source: https://opencode.ai/docs/build/plugins/gui/#slots-and-menus
---

# Menu items

Append items to the in-app menus, or to the native menu bar from the app half.

## Signature / Usage

An item on each server row, from the window half:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/init.js

```js
ctx.AddMenuItem({
    menu: "server.row",
    id: "restart",
    title: "Restart",
    when: (key) => key.startsWith("wsl-lite:"),
    run: (key) => {
        const target = api();
        if (target && key) {
            target.start(key.slice("wsl-lite:".length));
        }
    },
});
```

An item in the native menu bar, from the app half:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/app.js

```js
ctx.AddMenubarItem({
    menu: "file",
    id: "refresh",
    label: "Refresh WSL Distros",
    run: () => {
        task.spawn(refresh);
    },
});
```

## Options / Props

### MenuItemSpec

An item of a host menu. Desktop's plugin API calls it `MenuItem`.

| Field | Type | Description |
| --- | --- | --- |
| `menu` | `MenuName` | The menu. |
| `id` | `string` | Its id within the plugin. |
| `title` | `string` | Its label. |
| `order` | `number \| undefined` | Ascending order. |
| `icon` | `IconName \| undefined` | `session.panel`: its icon. |
| `keybind` | `string \| undefined` | `session.panel`: a published command id whose shortcut it shows. |
| `description` | `string \| undefined` | `session.panel`: muted detail in launcher lists. |
| `primary` | `boolean \| undefined` | `session.panel`: + runs this item directly. |
| `when` | `((target: string, context?: MessageMenuContext) => boolean) \| undefined` | `server.row`: lists it only for rows where it returns true. `session.panel`: lists it only where it returns true for the session id. `session.message`: lists it only where it returns true for the message (receives `(messageId, context)`). |
| `opened` | `((sessionId: string) => boolean) \| undefined` | `session.panel`: what it opens is already in the session's strip, so the New tab view leaves it out. |
| `detail` | `((sessionId: string) => string \| null \| undefined) \| undefined` | `session.panel`: muted detail for the session, instead of `description`. |
| `enabled` | `((target: string, context?: MessageMenuContext) => boolean) \| undefined` | `server.row` and `session.message`: shows it disabled while it returns false (`session.message` receives `(messageId, context)`). |
| `hover` | `((sessionId: string) => void) \| undefined` | `session.panel`: runs once when the pointer comes onto its row in the + menu or the New tab view, before any press: the moment to get ready for it, such as `Browser.Prepare`. |
| `run` | `(target?: string, context?: MessageMenuContext) => void` | Runs it. `server.row` passes the row's server key; `session.message` passes `(messageId, context)`. |

### MenuName

A host menu a menu item joins.

| Value | Meaning |
| --- | --- |
| `"session.panel"` | The + menu before the side panel's tabs, and the New tab view. |
| `"server.add"` | The Add server menu in Settings › Servers. |
| `"server.row"` | The menu of each server row in Settings › Servers. `run` receives the row's server key. |
| `"session.message"` | A timeline message's action and context menu. `when`, `enabled`, and `run` receive the message id (and optional context object `{ sessionId, messageId, role, text }`). Since 1.14. |
| `"session.row"` | Session right-click context menu (sidebar, horizontal tab strip, Home, and header). `when`, `enabled`, and `run` receive the session id. Since 1.22. |
| `"composer.add"` | The composer `+` add menu. Appended below the built-in items. Since 1.22. |

### MessageMenuContext

Message context passed as the second argument to `session.message` menu item callbacks (`when`, `enabled`, `run`).

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string` | The session id. Since 1.14. |
| `messageId` | `string` | The message id. Since 1.14. |
| `role` | `string` | The message role (`"user"` or `"assistant"`). Since 1.14. |
| `text` | `string` | The message's plain text body. Since 1.14. |

### MenubarItemSpec

An item of the app menu bar. Desktop's plugin API calls it `MenubarItem`.

| Field | Type | Description |
| --- | --- | --- |
| `menu` | `MenubarMenu` | The submenu. |
| `id` | `string` | Its id within the plugin. |
| `label` | `string` | Its label. |
| `order` | `number \| undefined` | Ascending order. |
| `after` | `string \| undefined` | Optional sibling item id placement hint within the submenu. Since 1.15. |
| `bind` | `string \| undefined` | Its accelerator, such as `"mod+,"`. |
| `enabled` | `boolean \| (() => boolean) \| undefined` | False shows it disabled. A function makes it dynamic: the host calls it when refreshing or opening the menu. |
| `run` | `() => void` | Runs it. |

### MenubarMenu

A submenu of the app menu bar.

| Value | Meaning |
| --- | --- |
| `"app"` | The app menu. |
| `"file"` | File. |
| `"edit"` | Edit. |
| `"view"` | View. |
| `"go"` | Go. |
| `"window"` | Window. |
| `"help"` | Help. |

## Notes

- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#slots-and-menus (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Slot](./slot.md)
- [Dialogs, popovers and menus](./dialogs.md)
