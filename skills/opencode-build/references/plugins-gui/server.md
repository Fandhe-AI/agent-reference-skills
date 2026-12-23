---
source: https://opencode.ai/docs/build/plugins/gui/#contributions
---

# Server sources

Add a source of OpenCode servers, and read the servers that the app lists.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/app.js

```js
const source = ctx.AddServerSource({
    id: "distros",
    title: "WSL",
    order: 10,
    connect: async (id) => {
        const distro = distros[id];
        if (!distro) return false;
        if (distro.state !== "ready") {
            start(distro);
            while (distro.state === "starting") {
                await task.wait(0.25);
            }
        }
        return distro.state === "ready";
    },
    remove: (id) => {
        const distro = distros[id];
        if (distro && distro.process) {
            distro.process.Kill();
        }
    },
});
```

Publish its entries:

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/app.js

```js
function publish() {
    /** @type {ServerEntry[]} */
    const entries = Object.entries(distros).map(([name, distro]) => ({
        id: name,
        name,
        label: "WSL",
        state: distro.state,
        http: distro.url ? { url: distro.url } : undefined,
    }));
    entries.sort((a, b) => a.name.localeCompare(b.name));
    source.SetEntries(entries, listed);
}
```

## Options / Props

### ServerSourceSpec

A source of servers, such as SSH hosts or WSL distributions. Add it in the app half to list entries, and in each window half to draw them: the host runs a window half's `row`, `cover`, `connect`, `reconnect` and `remove`, else the app half's. Desktop's plugin API calls it `Server`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | Its id within the plugin. |
| `title` | `string` | Its name in Settings › Servers. |
| `order` | `number \| undefined` | Ascending order among sources. |
| `row` | `((view: View, props: ServerRowProps) => UiNode \| null \| undefined) \| undefined` | Draws an entry's connection row in Settings › Servers. Window halves only. |
| `cover` | `((view: View, props: ServerCoverProps) => UiNode \| null \| undefined) \| undefined` | Draws over a session or draft tab of an entry that is not `ready`, such as a disconnected SSH host's Reconnect panel. The tab stays mounted under it. Window halves only. |
| `connect` | `((id: string) => boolean) \| undefined` | Starts or signs in to an entry that is not ready (may be `async`). Home's Authenticate and a signed-out tab's Sign in run it. Return true once it is ready. The host gives up after 120 seconds. |
| `reconnect` | `((id: string) => void) \| undefined` | Runs when the event stream of a `managed` entry drops, so the plugin can reach it again, for example through a new tunnel. |
| `remove` | `((id: string) => void) \| undefined` | Runs before the host forgets an entry that Settings › Servers removes. Throw an error to keep the entry. |

### ServerSource

A server source a plugin added.

| Member | Type | Description |
| --- | --- | --- |
| `.SetEntries` | `(entries: ServerEntry[], ready: boolean) => void` | Replaces its entries. Once `ready`, the list is complete and the host forgets servers it no longer lists. |
| `.Withdraw` | `() => void` | Removes the source. |

### ServerEntry

One server a server source lists. Its key is `<plugin>:<id>`.

| Field | Type | Description |
| --- | --- | --- |
| `id` | `string` | The entry's id within the source. |
| `name` | `string` | The display name. |
| `label` | `string \| undefined` | A short badge after the name, such as `"WSL"`. |
| `state` | `ServerState` | Where it stands. |
| `listed` | `boolean \| undefined` | False keeps it out of the app's server list. Settings still shows it. Defaults to true. |
| `managed` | `boolean \| undefined` | The plugin keeps it reachable, as an SSH tunnel does: while the app checks a new endpoint, it shows a connecting spinner, not an unknown dot. Defaults to false. |
| `http` | `ServerEndpoint \| undefined` | Its endpoint, once `ready`. |

### ServerState

Where a contributed server stands.

| Value | Meaning |
| --- | --- |
| `"stopped"` | Not running. |
| `"starting"` | Starting up. |
| `"auth"` | Waiting for the user to sign in. |
| `"ready"` | Reachable. `http` holds its endpoint. |
| `"failed"` | Could not start. |
| `"incompatible"` | Runs a version this app does not support. |

### Servers service

The servers the app lists. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.List` | `() => ServerInfo[]` | Every listed server. |
| `.Current` | `() => string \| null` | The key of the server this window works with now. |
| `.Health` | `(key: string) => ServerHealth \| null` | A server's latest health check. |
| `.Connect` | `(key: string) => void` | Shows a listed server on Home. Every listed server stays connected, so nothing switches and no tab closes. Requires capability: `"servers"`. |
| `.Endpoint` | `(key?: string) => ServerEndpointInfo \| null` | Returns a server's base URL and `sameMachine` flag (defaults to the window's active server, or `local` in the app half). Never exposes credentials. Since 1.15. |
| `.Changed` | `Signal<[]>` | Fires when the list or a server's state changes. |

### ServerInfo

A server the app lists.

| Field | Type | Description |
| --- | --- | --- |
| `key` | `string` | Its key: `local` for the app's own server, `<plugin>:<id>` for a contributed server, or the address of a server added by address. |
| `name` | `string` | Its display name. |
| `label` | `string \| undefined` | Its badge, such as `"SSH"`. |
| `state` | `ServerState` | Where it stands. |
| `isLocal` | `boolean` | It runs on this machine. |
| `current` | `boolean` | This window works with it now: the server of the session or draft it shows, or of its Home. |
| `version` | `string \| undefined` | The version it reported. |

## Notes

- The `http` endpoint of a server entry can carry a `password` (HTTP basic). Do not log it, show it in the UI, or send it to an embed.
- Add the source in the app half so that every window shares one list.
- `AddServerSource` needs the `servers` capability in `plugin.toml`. The official sample targets contract 1.0 and declares none; see [Capabilities](./capabilities.md).
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#contributions (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Server requests and events](./servers-events.md)
- [Contracts and registries](./contracts-and-tokens.md)
