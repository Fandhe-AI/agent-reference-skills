---
source: https://opencode.ai/docs/build/plugins/gui/#share-contracts-and-registries
---

# Contracts and registries

Share a typed API between the two halves of a plugin or between plugins.

## Signature / Usage

Use `Contracts.Provide` and `Contracts.Use` to share a typed API between halves or plugins. For open N-to-1 lists, use
`Contracts.Register`, `Contracts.List`, and `Contracts.RegistryChanged`. Desktop plugins with `embeds` can also call the
synchronous `browser` contract.

```ts
const Contracts = ctx.GetService("Contracts")

Contracts.Register("acme.checks", { id: "lint", label: "Lint passed" })
const checks = Contracts.List("acme.checks")

const browser = Contracts.Use("browser").Get()
if (browser?.canOpen(sessionId)) browser.open(sessionId, "https://opencode.ai")
```

Window-half registry entries are scoped to the calling window. App-half entries are visible across all windows.

### Connect the two halves

The app half provides the contract:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/app.js

```js
Contracts.Provide("wsl-lite", {
    refresh: () => {
        task.spawn(refresh);
    },
    /** @param {string} name */
    start: (name) => {
        const distro = distros[name];
        if (distro) start(distro);
    },
});
```

The window half reads it. `wsl` is `Contracts.Use("wsl-lite")`:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/init.js

```js
/** @returns {WslApi | undefined} */
function api() {
    if (wsl.State() !== "active") return undefined;
    return /** @type {WslApi} */ (wsl.Get());
}
```

## Options / Props

### Contracts service

Typed values plugins share. A plugin may provide only ids under its own id. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Provide` | `(id: string, value: any) => Contribution` | Provides `value` under `id` (`<plugin>` or `<plugin>.<name>`). From the app half, for the whole process; from a window half, for that window. |
| `.Use` | `(id: string) => Live<any>` | Follows a contract another plugin provides. Keep working while it is not active. |
| `.Summary` | `() => Record<string, LiveState>` | Every contract id this half sees, with its state. |
| `.Register` | `(registryId: string, item: any) => Contribution` | Appends a copy-isolated data snapshot into open N-to-1 registry `registryId` (callers receive fresh clones, not JS-frozen objects). Window-half entries are scoped to the calling window; app-half entries are visible to all windows. Capped at 256 active registries, 1,024 total entries, and 128 entries per plugin. Automatically withdrawn on `Withdraw()`, hot-reload, or VM reap. Since 1.22. |
| `.List` | `(registryId: string) => any[]` | Returns all active items in registry `registryId` in registration order, recording a reactive dependency during surface renders. Since 1.22. |
| `.RegistryChanged` | `(registryId: string) => Signal<[string]>` | Signal fired with `registryId` whenever an entry is added to or withdrawn from that registry. Since 1.22. |

### Live

A contract another plugin provides, followed live. Written `Live<T>`.

| Member | Type | Description |
| --- | --- | --- |
| `.State` | `() => LiveState` | The provider's state. |
| `.Get` | `() => T \| null` | The provided value while the state is `active`. |
| `.Generation` | `() => number` | Changes on every state change and every new value: put it in a memo's version. |
| `.Changed` | `Signal<[LiveState]>` | Fires on every state change and every new value. |

### LiveState

The state of a contract another plugin provides.

| Value | Meaning |
| --- | --- |
| `"pending"` | Its provider is still loading or reloading. |
| `"active"` | Provided. `Get` returns it. |
| `"inactive"` | Its provider is off, absent, or does not run on this platform. |
| `"failed"` | Its provider failed to load or stopped. |

### BrowserContract

Host-provided narrow contract returned by `Contracts.Use("browser")`. Requires capability `"embeds"` on desktop.

| Member | Type | Description |
| --- | --- | --- |
| `.attached` | `(session: string \| BrowserSessionRef) => boolean` | Whether `session` is currently the window's routed, browser-eligible session (does not guarantee an open tab exists). Since 1.22. Desktop only. |
| `.canOpen` | `(session: string \| BrowserSessionRef, path?: string) => boolean` | Whether the caller may open a browser tab or preview for `session` (false when remote preview is disallowed or `embeds` is missing). Since 1.22. Desktop only. |
| `.open` | `(session: string \| BrowserSessionRef, url: string) => void` | Opens `url` in the session's browser pane. Since 1.22. Requires capability: `"embeds"`. Desktop only. |
| `.openFile` | `(session: string \| BrowserSessionRef, path: string) => void` | Opens a workspace file in the session's browser pane. Since 1.22. Requires capability: `"embeds"`. Desktop only. |
| `.experimental` | `BrowserContractExperimental` | Experimental consumer-owned browser tab controls. Since 1.22. |

## Notes

- URLs passed to the `browser` contract can originate from model output. Validate the scheme and host before opening them.
- A plugin may provide only ids under its own id.
- Keep working while the provider is not `active`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#share-contracts-and-registries (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Porting from Electron](./porting.md)
- [Browser and embeds](./embeds.md)
