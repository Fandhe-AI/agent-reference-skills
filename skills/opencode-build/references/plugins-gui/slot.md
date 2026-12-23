---
source: https://opencode.ai/docs/build/plugins/gui/#slots-and-menus
---

# Slot

Mount UI directly into a fixed place of the app shell.

## Signature / Usage

Slots mount your UI directly into the app shell, and menus append items to existing menus.

```ts
ctx.AddSlot({
  id: "strip",
  at: "window.top",
  render: () =>
    ui.frame({ direction: "row", h: 26, px: 12, align: "center", fill: "surface-1" }, [
      ui.badge({ text: "Acme ready", variant: "accent" }),
    ]),
})

ctx.AddMenuItem({
  id: "insert-note",
  menu: "composer.add",
  title: "Insert Acme note",
  run: () => Layout.OpenPanel("main"),
})
```

There are 19 `SlotName` targets and 6 `MenuName` targets.

| Group | Names |
| --- | --- |
| Window chrome | `window.top`, `window.bottom`, `window.right`, `window.overlay`, `titlebar.end` |
| Sidebar and home | `sidebar.header`, `sidebar.section`, `sidebar.footer`, `home.main`, `new-session.composer.after` |
| Session and panels | `session.header`, `session.location.menu`, `session.panel.end`, `session.panel.new`, `session.panel.new.list`, `session.message.footer`, `session.message.menu` |
| Composer | `composer.before`, `composer.toolbar` |
| Menus (`MenuName`) | `session.panel`, `session.row`, `session.message`, `composer.add`, `server.add`, `server.row` |

## Options / Props

### SlotSpec

Content for one of the shell's slots. Desktop's plugin API calls it `Slot`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `at` | `SlotName` | The slot. |
| `order` | `number \| undefined` | Ascending order. |
| `render` | `(view: View, props: SlotProps) => UiNode \| null \| undefined` | Draws its content, or `null \| undefined` for nothing. |

### SlotName

A fixed place in the app's shell that a slot fills.

| Value | Meaning |
| --- | --- |
| `"window.bottom"` | A full-width strip under the window content, above toasts. Receives `{ server?, directory?, sessionId?, width?, height? }`. |
| `"window.right"` | A full-height column at the logical trailing edge of the window content (left edge in RTL), clear of native titlebar/caption chrome and above window.bottom. Receives `{ server?, directory?, sessionId?, width?, height? }`. Since 1.17. |
| `"session.header"` | The end of the session header, before the usage numbers. |
| `"session.location.menu"` | Rows in the session's project and location menu. |
| `"session.panel.end"` | The actions after the side panel's tabs. |
| `"session.panel.new"` | The top of the side panel's New tab view, above its launchers. |
| `"session.panel.new.list"` | Below the launchers of the side panel's New tab view, before Recently closed. |
| `"home.main"` | Rendered in the Home view above the session list. Receives `{ server?, directory? }`. Since 1.14. |
| `"new-session.composer.after"` | Rendered directly below the new-session (draft) composer. Receives `{ server?, directory? }`. Since 1.14. |
| `"session.message.footer"` | Rendered beneath each assistant turn in the session timeline. Receives `{ sessionId, messageId, model?, provider?, inputTokens, outputTokens, reasoningTokens, cacheReadTokens, cacheWriteTokens, cost, steps, completed }`. Since 1.14. |
| `"session.message.menu"` | Custom rows appended to a timeline message's action and context menu. Receives `{ sessionId, messageId, role, text }`. Since 1.14. |
| `"sidebar.section"` | Rendered as a custom section in the left navigation sidebar. Receives `{ server?, directory? }`. Since 1.14. |
| `"sidebar.header"` | Compact action area in the left navigation sidebar header. Receives `{ server?, directory? }`. Since 1.15. |
| `"sidebar.footer"` | Rendered below the session list in the left navigation sidebar, above titlebar items. Receives `{ server?, directory? }`. Since 1.21. |
| `"window.overlay"` | A full-window overlay layer drawn above window chrome and below modals/lightboxes (for splash screens, HUDs and visual effects). Receives `{ server?, directory?, sessionId?, width?, height? }`. Since 1.14. |
| `"window.top"` | A full-width strip above the window body. Receives `{ server?, directory?, sessionId?, width?, height? }`. Since 1.22. |
| `"composer.before"` | Rendered directly above the composer on session and draft routes. Receives `{ server?, directory?, sessionId?, draft }`. Since 1.22. |
| `"composer.toolbar"` | Rendered inside the composer toolbar before its spacer. Receives `{ server?, directory?, sessionId?, compact }`. Since 1.22. |
| `"titlebar.end"` | Rendered in the titlebar trailing cluster across both Top-Tabs and Side-Tabs layouts. Receives `{ server?, directory?, sessionId? }`. Since 1.22. |

### SlotProps

What a slot's render receives.

| Field | Type | Description |
| --- | --- | --- |
| `sessionId` | `string \| undefined` | Session slots: the session. |
| `directory` | `string \| undefined` | Session slots: its workspace folder. |
| `active` | `boolean \| undefined` | `session.header`: the timeline is on screen. |
| `compact` | `boolean \| undefined` | `session.header`: the title needs the room, so draw the compact form. |
| `shown` | `boolean \| undefined` | `session.location.menu`: the menu is open. |
| `pane` | `string \| undefined` | New tab slots: the pane (`side`, `split`, or `bottom`). |
| `width` | `number \| undefined` | New tab, `window.bottom`, and `window.right` slots: the available width in points. |
| `height` | `number \| undefined` | `window.bottom` and `window.right` slots: the available height in points. Since 1.17. |
| `focusToken` | `number \| undefined` | New tab slots: incremented when the user explicitly asked for this New tab, so its first field takes focus once. |
| `server` | `string \| undefined` | Home, draft, sidebar, and overlay slots: the active server key. Since 1.14. |
| `messageId` | `string \| undefined` | `session.message.footer` and `session.message.menu`: the message id. Since 1.14. |
| `model` | `string \| undefined` | `session.message.footer`: the model id that produced the turn. Since 1.14. |
| `provider` | `string \| undefined` | `session.message.footer`: the provider id that produced the turn. Since 1.14. |
| `inputTokens` | `number \| undefined` | `session.message.footer`: input tokens consumed by the turn. Since 1.14. |
| `outputTokens` | `number \| undefined` | `session.message.footer`: output tokens produced by the turn. Since 1.14. |
| `reasoningTokens` | `number \| undefined` | `session.message.footer`: reasoning tokens produced by the turn. Since 1.14. |
| `cacheReadTokens` | `number \| undefined` | `session.message.footer`: cache-read tokens for the turn. Since 1.14. |
| `cacheWriteTokens` | `number \| undefined` | `session.message.footer`: cache-write tokens for the turn. Since 1.14. |
| `cost` | `number \| undefined` | `session.message.footer`: total USD cost of the turn. Since 1.14. |
| `steps` | `number \| undefined` | `session.message.footer`: number of assistant steps in the turn. Since 1.14. |
| `completed` | `boolean \| undefined` | `session.message.footer`: true when the turn has finished. Since 1.14. |
| `role` | `string \| undefined` | `session.message.menu`: the message role (`"user"` or `"assistant"`). Since 1.14. |
| `text` | `string \| undefined` | `session.message.menu`: the message's plain text body. Since 1.14. |
| `draft` | `boolean \| undefined` | `composer.before`: true when rendered on the draft (new-session) route. Since 1.22. |

## Notes

- The snippet reads `Layout` from `ctx.GetService("Layout")`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#slots-and-menus (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Menu items](./menu-item.md)
- [Build UI](./build-ui.md)
