---
source: https://opencode.ai/docs/build/plugins/gui/#keep-state
---

# Stored state

Keep values across windows, sessions, hot reloads and launches.

## Signature / Usage

Pick the storage option that fits how long the value should live.

| State | Use |
| --- | --- |
| Saved with the app across windows | `Store.Value` and `Store.SessionValue` (declare names under `[[stores]]`) |
| Reactive in-memory window state | `Store.Memory` (no disk write or `[[stores]]` entry) |
| Editable text | `ctx.CreateEditor` with `ui.field` (UTF-8 `Selection`/`SetSelection`, UTF-16 `SelectionUtf16`/`SetSelectionUtf16`) |
| Plain objects across a hot reload | Local variables passed to `ctx.BindHotState` |
| Confined plugin files | `App.ReadDataFileAsync`, `App.ReadDataBytesAsync`, `App.WriteDataFileAsync`, `App.ListDataDirAsync`, `App.DeleteDataFileAsync` |

```ts
const App = ctx.GetService("App")

await App.WriteDataFileAsync("cache.json", JSON.stringify({ updated: Date.now() }))
const raw = await App.ReadDataFileAsync("cache.json")
```

Confined `App` data writes require no extra capability. They are serialized per plugin under a shared 64 MiB quota across
`PluginDataDir` and `TempDir`.

### Use a stored value

`showSpend` is `Store.Value("show-spend", true)`:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/session-stats/init.js

```js
ctx.AddSetting({
    id: "show-spend",
    title: "Show session spend",
    description: "Display the session's cost in USD in the Session stats panel",
    keywords: "cost spend usd billing stats",
    render: (view) =>
        ui.switch({
            key: "session-stats-show-spend",
            label: "Show session spend",
            checked: showSpend.Get(),
            onChange: view.Handler((event) => {
                showSpend.Set(event.checked === true);
            }),
        }),
});
```

## Options / Props

### Store service

Values the host saves for this plugin in the app's database. Both halves and every window share one copy. Every value is in memory before the plugin's setup runs, so a read never waits and has the saved value. A `Set` changes the value at once; it reaches the disk within 250 ms, and always when a window hides or closes and when the app quits. Names starting `rune.` are the host's own. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Value` | `<T>(name: string, defaultValue: T) => StoreValue<T>` | A global value. |
| `.SessionValue` | `<T>(name: string, defaultValue: T) => SessionStoreValue<T>` | A value per session, kept apart for each server. |
| `.Memory` | `<T>(name: string, initial: T) => StoreValue<T>` | An ephemeral in-memory value that survives plugin hot reloads, is never written to SQLite, and resets on app restart. Since 1.14. |

### StoreValue

A value the host saves for this plugin with the app's state. Written `StoreValue<T>`.

| Member | Type | Description |
| --- | --- | --- |
| `.Get` | `() => T` | The value, or the default. |
| `.Set` | `(value: T) => void` | Saves a new value. It must be plain data: `null \| undefined`, booleans, numbers, strings, arrays and plain objects of them. Setting the value it already holds writes nothing. |
| `.Version` | `() => number` | Changes with every `Set`: put it in a memo's version. |
| `.Changed` | `Signal<[T]>` | Fires with the new value, also when another window sets it. |

### SessionStoreValue

A value the host saves for this plugin per session. Each keeps the 50 sessions used last (read or set): a 51st session's value replaces the one used longest ago. Written `SessionStoreValue<T>`.

| Member | Type | Description |
| --- | --- | --- |
| `.Get` | `(sessionId: string) => T` | The session's value, or the default. |
| `.Set` | `(sessionId: string, value: T) => void` | Saves a new value for the session. It must be plain data. Setting the value it already holds writes nothing. |
| `.Version` | `() => number` | Changes with every `Set` for any session: put it in a memo's version. |
| `.Changed` | `Signal<[string, T]>` | Fires with the session id and its new value. |

### DataFileOptions

Options for `App.*Data*Async` confined plugin storage calls.

| Field | Type | Description |
| --- | --- | --- |
| `temp` | `boolean \| undefined` | When true, scope to `App.TempDir()` instead of `App.PluginDataDir()`. Since 1.22. |
| `createDirs` | `boolean \| undefined` | When true (default for writes), create missing parent folders inside the plugin's directory. Since 1.22. |

### Secrets service

OS-backed encrypted secret storage (macOS Keychain, Windows Credential Manager, Linux Secret Service), namespaced per plugin (`opencode.plugin.<id>`) at the API boundary. Fail-closed: never falls back to plaintext files. Keys must match `[A-Za-z0-9._-]` (1..128 bytes, no leading `-`), and values are capped uniformly at 2560 bytes. Halves: window, app. Since 1.15. Requires capability: `"secrets"`.

| Member | Type | Description |
| --- | --- | --- |
| `.Available` | `() => boolean` | True when an OS keyring backend is available on this platform. Since 1.15. |
| `.GetAsync` | `(key: string) => Promise<string \| null>` | Reads a secret stored under `key` (`[A-Za-z0-9._-]`, 1..128 bytes) in this plugin's namespace (`opencode.plugin.<id>`), or `null \| undefined` when absent or unavailable. Async (`Promise`). Since 1.15. |
| `.SetAsync` | `(key: string, value: string) => Promise<boolean>` | Stores a secret (up to 2560 bytes) under `key` (`[A-Za-z0-9._-]`, 1..128 bytes) in this plugin's namespace. Returns false if unavailable, oversized, or refused. Async (`Promise`). Since 1.15. |
| `.DeleteAsync` | `(key: string) => Promise<boolean>` | Deletes a secret stored under `key` in this plugin's namespace. Returns false if absent or unavailable. Async (`Promise`). Since 1.15. |

## Notes

- `Secrets` keeps credentials in the OS keychain and needs the `secrets` capability.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#keep-state (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Manifest and folder](./define-plugin.md)
- [Settings pages](./settings-page.md)
