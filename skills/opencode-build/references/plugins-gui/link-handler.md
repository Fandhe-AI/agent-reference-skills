---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# LinkHandler

Open the links that your plugin matches.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/workbench/init.js

```js
ctx.AddLinkHandler({
    id: "localhost",
    priority: 10,
    match: (link) => /^https?:\/\/localhost[:/]/.test(link.href),
    open: (link) => {
        task.spawn(async () => {
            if (preview) {
                preview.Navigate(link.href);
            } else {
                preview = await Browser.OpenAsync({ url: link.href, sessionId: link.sessionId });
            }
            Layout.OpenPanel("preview", { sessionId: link.sessionId, background: link.background });
        });
    },
});
```

## Options / Props

### LinkHandlerSpec

Opens local links it matches. The matching handler with the highest priority wins. Desktop's plugin API calls it `LinkHandler`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `priority` | `number \| undefined` | Higher wins. Defaults to 0. |
| `match` | `(link: Link) => boolean` | Whether it opens the link. Must be synchronous. |
| `open` | `(link: Link) => void` | Opens a link `match` accepted. |
| `exists` | `((link: Link) => boolean) \| undefined` | Whether the target exists, so text renders as a link. It must not read file contents. |

### Link

A local link the app routes to a link handler.

| Field | Type | Description |
| --- | --- | --- |
| `href` | `string` | The target: a path, a URL or a `file://` link. |
| `origin` | `string \| undefined` | The plugin that produced the linked item. |
| `exact` | `boolean \| undefined` | The path is a known workspace file, not a guess from text. |
| `background` | `boolean \| undefined` | Must not switch the narrow-screen view. |
| `base` | `string \| undefined` | The workspace-relative folder the link was written in. |
| `sessionId` | `string \| undefined` | The session the link belongs to. |

### Links service

Routes local links to the plugins that handle them. Halves: window.

| Member | Type | Description |
| --- | --- | --- |
| `.Open` | `(link: Link) => boolean` | Opens a link with the best handler. False when no handler matches. |
| `.Exists` | `(link: Link) => boolean` | Whether a handler matches and says the target exists. |

## Notes

- The link text and target come from a message and are untrusted. Validate the scheme and path before opening them.
- The `Browser` service that the snippet calls needs the `embeds` capability in `plugin.toml`. The official sample targets contract 1.0 and declares none; see [Capabilities](./capabilities.md).
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Browser and embeds](./embeds.md)
- [File viewers and workspace](./file-viewer.md)
