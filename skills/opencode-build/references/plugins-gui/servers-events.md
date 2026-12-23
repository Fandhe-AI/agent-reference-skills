---
source: https://opencode.ai/docs/build/plugins/gui/#react-to-events-and-do-async-work
---

# Server requests and events

Send requests to the OpenCode server, react to its events, and redraw when data changes.

## Signature / Usage

The host cannot see writes to your local variables. After changing data that a render reads, call `.Fire()` on a signal
from `ctx.CreateSignal()` and put its `.Version()` in the `view.Memo` key.

```ts
const Server = ctx.GetService("Server")
const changed = ctx.CreateSignal()

Server.OnEvent("session.updated", { allServers: true }).Connect((event) => {
  if (event.server) changed.Fire()
})

function refresh(sessionId: string) {
  task.spawn(async () => {
    const res = await Server.RequestAsync("GET", `/api/session/${sessionId}`)
    if (res.ok) changed.Fire()
  })
}
```

- Every event source is a signal with `.Connect`, `.Once`, and `.Wait`. Connections end when the half stops.
- Methods ending in `Async` return a `Promise`. Call them with `await` inside an `async` handler, a signal callback, or
  `task.spawn`.
- Render callbacks (`render`, `label`, `show`, `match`) must stay synchronous and read cached values.

### Call your server part

`Server.RpcAsync(rpcId, method, input)` calls a method on your server part's [RPC](https://opencode.ai/docs/build/plugins/rpc/). It needs the
`server-rpc` capability, or `server-write` which includes it.

```ts
const res = await Server.RpcAsync("acme", "search", { query: "todo" })
if (res.ok) console.log(res.json)
```

## Options / Props

### Server service

The OpenCode server this window works with: the server of the session or draft it shows, so a panel in a tab from another server talks to that server. A path that starts with `local:` goes to the app's own server. In the app half, the app's own server. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.RequestAsync` | `(method: HttpMethod, path: string, body?: any, options?: ServerRequestOptions) => Promise<ServerResponse>` | Sends a request with a JSON body, off the UI thread. Pass `options.server` to target any connected server. Async (`Promise`). |
| `.Resource` | `(path: string, version: MemoVersion, items?: boolean, options?: ServerResourceOptions) => Resource` | A GET of `path`, cached until `version` changes. Safe in a render: it is synchronous, and the window redraws when the answer lands. With `items`, a list's answer comes split into `items` off the UI thread instead of decoded into `json`. Since 1.14, pass `options` (or an options object as the 3rd argument) with `server` to target any connected server. |
| `.Invalidate` | `(prefix: string) => void` | Drops this plugin's cached reads whose path starts with `prefix`. |
| `.OnEvent` | `(prefix: string, options?: ServerEventOptions) => Signal<[ServerEvent]>` | A signal for server events whose type starts with `prefix`. Fires for the window's active server by default; since 1.14, pass `options.server` for a specific connected server or `*` for all connected servers. |
| `.EncodeUri` | `(text: string) => string` | Percent-encodes text for a path or query. |
| `.Version` | `() => string \| null` | The version it reported. |
| `.IsLocal` | `() => boolean` | It runs on this machine. |
| `.IsLive` | `() => boolean` | The window works with a live server rather than an offline fixture. Since 1.5. |
| `.CanWrite` | `() => boolean` | The app may change things on it. |
| `.PairAsync` | `(options?: ServerRequestOptions) => Promise<PairingCode \| null>` | Requests a short-lived device pairing code from the server (`POST /api/pair`). Returns `null \| undefined` on failure. Async (`Promise`). Since 1.15. Requires capability: `"server-write"`. |
| `.RpcAsync` | `(rpcId: string, method: string, input?: any, options?: ServerRequestOptions) => Promise<ServerResponse>` | Calls a server plugin RPC method (`POST /api/rpc/<rpcId>/<method>`). Also satisfied by `server-write`. Async (`Promise`). Since 1.15. Requires capability: `"server-rpc"`. |
| `.Connected` | `Signal<[boolean]>` | Fires as its event connection goes up or down. |

### ServerRequestOptions

Options for `Server.RequestAsync`, `Server.PairAsync`, and `Server.RpcAsync`.

| Field | Type | Description |
| --- | --- | --- |
| `server` | `string \| undefined` | Target server key (`ServerInfo.key`, `local` for the app's own server). Defaults to the window's active server. Since 1.14. |
| `directory` | `string \| undefined` | Optional workspace directory scope sent as the request location. Since 1.15. |
| `headers` | `Record<string, string> \| undefined` | Optional extra HTTP request headers (authorization and hop-by-hop headers are ignored). Since 1.15. |
| `timeout` | `number \| undefined` | Optional request timeout in seconds, clamped to 1..300. Since 1.15. |

### ServerResponse

A server's answer.

| Field | Type | Description |
| --- | --- | --- |
| `ok` | `boolean` | A 2xx status. |
| `status` | `number` | The HTTP status. 0 when nothing answered. |
| `json` | `any \| undefined` | The body as JSON, when it is JSON. |
| `text` | `string` | The body as text. |
| `error` | `string \| undefined` | Why it failed. |

### ServerEventOptions

Options for `Server.OnEvent`.

| Field | Type | Description |
| --- | --- | --- |
| `server` | `string \| undefined` | Filter events to this server key (`ServerInfo.key`, `local` for the app's own server, or `*` for all connected servers). When omitted, only events from the window's active server fire. Since 1.14. |
| `allServers` | `boolean \| undefined` | When true (and `server` is omitted), deliver events from all connected servers (`server: "*"`). Since 1.22. |

### ServerEvent

One event from the server's event stream.

| Field | Type | Description |
| --- | --- | --- |
| `type` | `string` | The event type, such as `"session.updated"`. |
| `data` | `any` | The event's payload. |
| `serverId` | `string` | The key of the server that sent it: a `ServerInfo.key`, `local` for the app's own server. |
| `server` | `string \| undefined` | Alias for `serverId`, populated on multi-server `Server.OnEvent` subscriptions. Since 1.22. |
| `directory` | `string \| undefined` | The workspace folder it concerns. |

### Resource

A cached server read.

| Field | Type | Description |
| --- | --- | --- |
| `status` | `ResourceStatus` | Its state. |
| `json` | `any \| undefined` | The answer as JSON, when it is JSON and the read didn't ask for `items`. |
| `items` | `ResourceItem[] \| undefined` | For a read that asked for them, the items its answer lists (`{ "data": [...] }` or `[...]`), split off the UI thread; `json` is the rest of the answer then. |
| `text` | `string \| undefined` | The answer as text. |
| `error` | `string \| undefined` | Why it failed. |
| `generation` | `number` | Changes with every new answer: put it in a memo's version. |

### Signal

An event source. Connections disconnect on their own when the plugin half that made them goes away. Written `Signal<T extends unknown[] = []>`.

| Member | Type | Description |
| --- | --- | --- |
| `.Connect` | `(callback: (...args: T) => void) => Connection` | Calls `callback` on every fire; the callback may be `async` and `await` Promises. |
| `.Once` | `(callback: (...args: T) => void) => Connection` | Calls `callback` on the next fire only. |
| `.Wait` | `() => Promise<T extends [] ? void : T extends [infer Single] ? Single : T>` | Resolves on the next fire with its values. Async (`Promise`). |

### ScriptSignal

A signal a plugin fires itself, from `ctx.CreateSignal()`. Its version counts fires: put it in a memo's version. Written `ScriptSignal<T extends unknown[] = []>`.

| Member | Type | Description |
| --- | --- | --- |
| `.Connect` | `(callback: (...args: T) => void) => Connection` | Calls `callback` on every fire; the callback may be `async` and `await` Promises. |
| `.Once` | `(callback: (...args: T) => void) => Connection` | Calls `callback` on the next fire only. |
| `.Wait` | `() => Promise<T extends [] ? void : T extends [infer Single] ? Single : T>` | Resolves on the next fire with its values. Async (`Promise`). |
| `.Fire` | `(...args: T) => void` | Fires the signal, adds 1 to its version and asks the window to redraw. |
| `.Version` | `() => number` | How many times the signal fired. |

### Connection

One connection to a signal.

| Member | Type | Description |
| --- | --- | --- |
| `.Connected` | `boolean` | False once disconnected. |
| `.Disconnect` | `() => void` | Stops the callback. Does nothing when already disconnected. |

## Notes

- Render callbacks must be synchronous. Use `Server.Resource` for a cached read inside a render.
- Every request other than `GET` or `HEAD` needs `server-write`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#react-to-events-and-do-async-work (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Build UI](./build-ui.md)
- [Capabilities](./capabilities.md)
- [Sessions](./sessions-screen.md)
