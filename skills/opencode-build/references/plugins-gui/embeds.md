---
source: https://opencode.ai/docs/build/plugins/gui/#native-views
---

# Browser and embeds

Show a page in the embedded browser, or an isolated web surface that your plugin owns.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/workbench/init.js

```js
ctx.AddPanel({
    id: "preview",
    title: "Preview",
    icon: "globe",
    launcher: false,
    render: () => {
        const tab = preview;
        if (!tab) {
            return ui.col({ w: "full", h: "full", center: true }, [
                ui.text("Open a localhost link to preview it.", { color: "text-weak" }),
            ]);
        }
        return ui.browserSurface({ key: `page-${tab.Id}`, tab, w: "full", h: "full" });
    },
});
```

## Options / Props

### Embeds service

Isolated live web surfaces owned by this plugin (parity with Desktop's `ctx.embeds.View`). Each embed runs in a private context with no access to user cookies, history, extensions or workspace files, and is closed automatically on plugin dispose or reload. Halves: window. Since 1.14. Requires capability: `"embeds"`. Desktop only.

| Member | Type | Description |
| --- | --- | --- |
| `.Available` | `() => boolean` | Whether the host's web embed engine is available on this build and platform. |
| `.CreateAsync` | `(opts?: EmbedCreateOptions) => Promise<string>` | Creates an isolated embedded web surface and returns its opaque embed id. Async (`Promise`). |
| `.Navigate` | `(id: string, url: string) => void` | Navigates embed `id` to `url` after enforcing URL policy (`https://`, loopback `http://`, `about:blank`, or `data:text/html`). |
| `.Reload` | `(id: string) => void` | Reloads embed `id`. |
| `.Back` | `(id: string) => void` | Navigates embed `id` back in its own history. |
| `.Forward` | `(id: string) => void` | Navigates embed `id` forward in its own history. |
| `.Close` | `(id: string) => void` | Closes embed `id` and frees its backing web surface. |
| `.State` | `(id: string) => EmbedState` | Current status, URL, title, loading, history and error state of embed `id`. |
| `.EvalAsync` | `(id: string, js: string) => Promise<any>` | Evaluates JavaScript inside this plugin's own embed `id` and returns the JSON-serializable result. Async (`Promise`). |
| `.InsertCss` | `(id: string, css: string) => string \| null` | Injects a scoped stylesheet into this plugin's own embed `id` and returns an opaque `cssKey` for `RemoveCss` (or `null \| undefined` if unavailable). Since 1.15. |
| `.RemoveCss` | `(id: string, cssKey: string) => void` | Removes a previously injected stylesheet identified by `cssKey` from embed `id`. Since 1.15. |
| `.PostMessage` | `(id: string, payload: any) => boolean` | Dispatches a JSON-serializable message into this plugin's own embed `id` as an `opencode:message` CustomEvent. Since 1.15. |
| `.CaptureAsync` | `(id: string) => Promise<ImageId \| null>` | Captures a screenshot of this plugin's own embed `id` into the plugin's `Images` store and returns its `ImageId`, or `null \| undefined` if unavailable. Async (`Promise`). Since 1.15. |
| `.Changed` | `Signal<[string]>` | Fires with an embed's id when its status, URL, title, loading state or error changes. |
| `.Message` | `Signal<[string, any]>` | Fires with `(embedId, payload)` when the page inside this plugin's own embed posts a message via `window.opencode.postMessage(payload)`. Since 1.15. |

### EmbedCreateOptions

Options for `Embeds.CreateAsync`.

| Field | Type | Description |
| --- | --- | --- |
| `url` | `string \| undefined` | Initial URL (`https://`, loopback `http://127.0.0.1` / `http://localhost`, `about:blank`, or `data:text/html`). |
| `html` | `string \| undefined` | Inline HTML document rendered inside an isolated private context. |
| `title` | `string \| undefined` | Initial title shown before the document sets one. |
| `width` | `number \| undefined` | Initial logical viewport width in points. |
| `height` | `number \| undefined` | Initial logical viewport height in points. |
| `backgroundColor` | `Color \| undefined` | Optional background color (semantic token or hex) painted behind the embed surface before first load. Since 1.15. |
| `css` | `string \| undefined` | Optional initial CSS injected into the embed once its document loads. Since 1.15. |

### EmbedState

Current state of an embedded web surface returned by `Embeds.State`.

| Field | Type | Description |
| --- | --- | --- |
| `status` | `"loading" \| "ready" \| "error" \| "unavailable" \| "closed"` | Embed lifecycle phase. |
| `url` | `string` | Current document URL. |
| `title` | `string` | Current document title. |
| `loading` | `boolean` | Whether a navigation or reload is currently in progress. |
| `canGoBack` | `boolean` | Whether back history navigation is available. |
| `canGoForward` | `boolean` | Whether forward history navigation is available. |
| `error` | `string \| undefined` | Last policy refusal or page load error, when present. |

### Browser service

Pages in this window's embedded browser, each a tab of a session's side region. Halves: window. Requires capability: `"embeds"`. Desktop only.

| Member | Type | Description |
| --- | --- | --- |
| `.OpenAsync` | `(spec: BrowserOpenSpec) => Promise<BrowserTab \| null>` | Opens a page in a new tab of a session's side region, and returns it once its tab is there, or `null` when unavailable. Async (`Promise`). |
| `.Tabs` | `(sessionId?: string) => BrowserTab[]` | Session `sessionId`'s open pages, oldest first; without a session, every open page. |
| `.Get` | `(id: string) => BrowserTab \| null` | An open page by id. |
| `.List` | `(sessionId: string, open?: string[]) => BrowserTabInfo[]` | The pages of the stored tabs `open` names, in that order, for a panel's `list`. |
| `.Active` | `(sessionId: string) => BrowserTab \| null` | The page a session shows: its selected browser tab, else its newest open page, else the page the engine shows. |
| `.Selected` | `(sessionId?: string) => BrowserTab \| null` | The page whose tab is selected in a session's open side region (the routed session by default). |
| `.Focused` | `() => BrowserTab \| null` | The routed session's selected page while the keyboard is in its pane: its page, or a field of this plugin's. |
| `.Available` | `() => boolean` | Pages can open here: this build has a browser engine for its platform. |
| `.Engine` | `() => BrowserEngine` | Where the browser engine stands. |
| `.NormalizeUrl` | `(url: string, sessionId?: string) => string` | Normalizes a URL for `sessionId`'s URL policy (adding `http://` or `https://` when omitted), or raises the agent refusal message when the URL is not supported. |
| `.Prepare` | `(seconds?: number) => void` | A page is likely to open within `seconds` (5 by default, at most 60): the pointer is on a launcher for one, or an agent that uses the browser starts a turn. The engine's process starts now, so the page doesn't wait for it, and stops again once `seconds` pass with no page opened; a later call's `seconds` replace the earlier's. Does nothing while a page is open or the engine runs, and never downloads it: call it on a sign of intent, not at launch or on a timer. |
| `.Changed` | `Signal<[string]>` | Fires with a page's id when its address, title or loading changes, or it closes. |
| `.Picked` | `Signal<[BrowserPick]>` | Fires when the element picker picks an element. |

### BrowserOpenSpec

A page to open.

| Field | Type | Description |
| --- | --- | --- |
| `url` | `string` | The URL, or a local `:port`. Defaults to `about:blank`. |
| `sessionId` | `string \| undefined` | The session whose side region gets the page's tab. Defaults to the routed session. |
| `background` | `boolean \| undefined` | Opens the tab without moving the keyboard: focus stays where it is. |
| `pane` | `string \| undefined` | The side-region pane (`side`, `split`, or `bottom`) to open the page's tab in. |

## Notes

- URLs can originate from model output; validate the scheme and host before opening them. Load only content you trust, and treat `Embeds.Message` payloads as untrusted input.
- Each of the two services needs the `embeds` capability in `plugin.toml`. The official sample targets contract 1.0 and declares none; see [Capabilities](./capabilities.md).
- `Browser` and `Embeds` are desktop only.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#native-views (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [LinkHandler](./link-handler.md)
- [Contracts and registries](./contracts-and-tokens.md)
