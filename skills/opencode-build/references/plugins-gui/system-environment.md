---
source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands
---

# App, system and processes

Read the app and the system, start processes, and make network requests.

## Signature / Usage

Snippet taken from https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/samples/wsl-lite/app.js

```js
const out = await Process.RunAsync({
    program: "wsl.exe",
    args: ["--list", "--quiet"],
    encoding: "utf16le",
    timeout: 10,
});
if (!out.ok) {
    Console.Error("wsl.exe --list failed", out.stderr);
    return;
}
```

## Options / Props

### App service

The running app. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.Version` | `string` | The app's version. |
| `.Channel` | `Channel` | Its release channel. |
| `.Platform` | `Platform` | The operating system. |
| `.Commit` | `string \| undefined` | The commit this build was made from, when the build knows it. |
| `.BetaNotes` | `any \| undefined` | The changes a local or beta build carries (Desktop's `OPENCODE_BETA_NOTES`): `{ sha, commits, notes }`, each note `{ type, summary, sha, pr?, author? }`, newest first; `null \| undefined` in other builds. |
| `.Locale` | `() => string` | The interface language, such as `"en"`. |
| `.Arg` | `(name: string) => string \| null` | The value of command-line option `--name`. |
| `.LogsDir` | `() => string \| null` | The folder the app writes its logs to. |
| `.DownloadsDir` | `() => string \| null` | The folder the app saves downloads to. |
| `.ReducedMotion` | `() => boolean` | True when reduced motion is enabled by system preference, app setting, or `--reduced-motion`. Since 1.14. |
| `.Announce` | `(message: string, politeness?: AnnouncePoliteness) => void` | Announces status text to assistive technology / screen readers (`"polite"` by default). Since 1.15. |
| `.LocaleChanged` | `Signal<[string]>` | Fires with the new interface language. |
| `.ReducedMotionChanged` | `Signal<[boolean]>` | Fires when the effective reduced-motion preference changes. Since 1.14. |
| `.CliCommand` | `() => CliCommand \| null` | Returns the OpenCode CLI command and prefix arguments resolved by the host, or `null \| undefined` when unavailable. Since 1.15. |
| `.HostWindowCount` | `() => number` | Number of currently open main host windows. Since 1.15. |
| `.PluginOptions` | `() => Record<string, any>` | This plugin's user-configured options object from `opencode.json`, or an empty object when unset. Since 1.15. |
| `.PluginDataDir` | `() => string` | Per-plugin persistent data directory (`<data>/plugin-data/<id>`), strictly scoped to this plugin. Since 1.15. |
| `.TempDir` | `() => string` | Per-plugin scratch temporary directory, strictly scoped to this plugin and cleaned up on app exit. Since 1.15. |
| `.ReadDataFileAsync` | `(relPath: string, options?: DataFileOptions) => Promise<string \| null>` | Reads a UTF-8 file confined strictly inside this plugin's `PluginDataDir` (or `TempDir` when `options.temp` is true). Async (`Promise`). Since 1.22. Desktop only. |
| `.ReadDataBytesAsync` | `(relPath: string, options?: DataFileOptions) => Promise<Uint8Array \| null>` | Reads raw bytes confined strictly inside this plugin's `PluginDataDir` (or `TempDir` when `options.temp` is true). Async (`Promise`). Since 1.22. Desktop only. |
| `.WriteDataFileAsync` | `(relPath: string, content: string \| Uint8Array, options?: DataFileOptions) => Promise<WriteFileResult>` | Atomically writes text or bytes inside this plugin's `PluginDataDir` (or `TempDir`), serialized per plugin under a combined 64 MiB quota across both persistent and temporary roots. Async (`Promise`). Since 1.22. Desktop only. |
| `.ListDataDirAsync` | `(relPath?: string, options?: DataFileOptions) => Promise<DirEntry[] \| null>` | Lists entries confined inside this plugin's `PluginDataDir` (or `TempDir`). Async (`Promise`). Since 1.22. Desktop only. |
| `.DeleteDataFileAsync` | `(relPath: string, options?: DataFileOptions) => Promise<boolean>` | Deletes a file or empty directory confined inside this plugin's `PluginDataDir` (or `TempDir`). Async (`Promise`). Since 1.22. Desktop only. |
| `.SetBadge` | `(count?: number) => void` | Sets the app's dock/taskbar badge count, or clears this plugin's badge when `null \| undefined` or <= 0. Safe no-op on unsupported platforms. Since 1.15. |
| `.BeforeQuit` | `Signal<[]>` | Fires in the app half during application shutdown before exit for synchronous cleanup and detached `Process.Spawn({ detached: true })` launches (long async work may not complete before exit). Since 1.15. |
| `.HostWindowClosed` | `Signal<[number]>` | Fires with the remaining open host window count when a main host window closes. Since 1.15. |
| `.Route` | `() => RouteInfo` | Returns the window's current route, recording a reactive dependency during renders. Since 1.22. |
| `.RouteChanged` | `Signal<[RouteInfo]>` | Fires whenever the window navigates to a different route or settings page. Since 1.22. |
| `.VisibilityChanged` | `Signal<[boolean]>` | Fires in the window half when the host window hides/minimizes (false) or becomes visible again (true). Since 1.15. |

### System service

The clipboard, the system browser and file manager, and the clock. Halves: window, app.

| Member | Type | Description |
| --- | --- | --- |
| `.CopyText` | `(text: string) => void` | Puts text on the clipboard. |
| `.ClipboardImageAsync` | `() => Promise<ClipboardImageResult \| null>` | Reads an image from the system clipboard into this plugin's `Images` store, returning its handle and pixel dimensions, or `null \| undefined` when the clipboard has no image. Window half only. Async (`Promise`). Since 1.14. Requires capability: `"clipboard-read"`. |
| `.ClipboardTextAsync` | `() => Promise<string \| null>` | Reads plain text from the system clipboard (capped at 4 MiB), or `null \| undefined` when empty. Window half only. Async (`Promise`). Since 1.22. Requires capability: `"clipboard-read"`. |
| `.OpenExternal` | `(url: string) => void` | Opens a URL in the system's browser. |
| `.Reveal` | `(path: string) => void` | Shows a path in the system's file manager. |
| `.Now` | `() => number` | The wall clock in milliseconds since the Unix epoch. |
| `.UtcOffset` | `(ms: number) => number` | The local time zone's offset from UTC in seconds, at that time. |
| `.FreePort` | `() => number \| null` | A TCP port nothing listens on now on the loopback address, for a server or tunnel a plugin starts. `null \| undefined` when the system has none. |
| `.RandomId` | `() => string` | A random version 4 UUID from the system's secure source, for passwords and tokens. |
| `.OpenPath` | `(path: string) => boolean` | Opens a file or folder confined to the active workspace, this plugin's data dir, or this plugin's temp dir using the OS default application. Since 1.15. |

### Process service

Child processes the host supervises. Halves: window, app. Requires capability: `"process"`. Desktop only.

| Member | Type | Description |
| --- | --- | --- |
| `.Spawn` | `(spec: ProcessSpec) => ProcessHandle` | Starts a process. A program that cannot start still returns a handle, whose `Exited` fires with the error. |
| `.RunAsync` | `(spec: ProcessSpec) => Promise<ProcessOutput>` | Starts a process and resolves when it exits, with all its output. Async (`Promise`). |

### ProcessSpec

A process to start.

| Field | Type | Description |
| --- | --- | --- |
| `program` | `string` | The program, as a path or a name on PATH. |
| `args` | `string[] \| undefined` | Its arguments, passed as they are, without a shell. |
| `env` | `Record<string, string> \| undefined` | Variables to add to the app's environment. |
| `cwd` | `string \| undefined` | Its working folder. |
| `stdin` | `string \| undefined` | Written to its stdin first. Stdin then closes unless `keepStdin` is set. |
| `keepStdin` | `boolean \| undefined` | Keeps stdin open for `Write`. |
| `timeout` | `number \| undefined` | Seconds before the host kills it. |
| `encoding` | `TextEncoding \| undefined` | How it encodes its output. Defaults to UTF-8, or UTF-16LE when its first output reads as that. |
| `stderrFile` | `boolean \| undefined` | Sends stderr to a file rather than a pipe, read back as one `stderr` chunk as it exits: for programs that never exit after writing to a stderr pipe, as Windows' OpenSSH does after a failure. |
| `detached` | `boolean \| undefined` | When true, the child process is detached and is not killed when the plugin disposes or the app quits. Since 1.15. |

### ProcessOutput

A finished process and all its output.

| Field | Type | Description |
| --- | --- | --- |
| `ok` | `boolean` | It ran and exited with 0. |
| `code` | `number \| undefined` | Its exit code. |
| `stdout` | `string` | Everything it wrote to stdout. |
| `stderr` | `string` | Everything it wrote to stderr. |
| `error` | `string \| undefined` | Why it could not start. |
| `timedOut` | `boolean` | Its timeout killed it. |
| `stdoutBytes` | `Uint8Array \| undefined` | Raw stdout bytes when `encoding` is `"bytes"`. Since 1.22. |
| `stderrBytes` | `Uint8Array \| undefined` | Raw stderr bytes when `encoding` is `"bytes"`. Since 1.22. |

### Http service

HTTP requests off the UI thread. Halves: window, app. Requires capability: `"network"`.

| Member | Type | Description |
| --- | --- | --- |
| `.FetchAsync` | `(request: HttpRequest) => Promise<HttpResponse>` | Sends a request. Async (`Promise`). |

### HttpRequest

An HTTP request.

| Field | Type | Description |
| --- | --- | --- |
| `url` | `string` | The URL. |
| `method` | `HttpMethod \| undefined` | Defaults to GET. |
| `headers` | `Record<string, string> \| undefined` | Request headers. |
| `body` | `string \| undefined` | A text body. |
| `json` | `any \| undefined` | A JSON body, instead of `body`. Sets the content type. |
| `basicAuth` | `BasicAuth \| undefined` | Sends `Authorization: Basic`. |
| `timeout` | `number \| undefined` | Seconds before it gives up. Defaults to 30. |
| `bytes` | `Uint8Array \| undefined` | A binary request body, instead of `body` or `json`. Since 1.15. |
| `responseType` | `HttpResponseType \| undefined` | How to decode the response body: `"text"` (default) or `"bytes"` (returns `bytes` `Uint8Array`, up to 64 MiB). Since 1.15. |

### HttpResponse

An HTTP answer.

| Field | Type | Description |
| --- | --- | --- |
| `ok` | `boolean` | A 2xx status. |
| `status` | `number` | The HTTP status. 0 when nothing answered. |
| `headers` | `Record<string, string>` | Response headers, with lowercase names. |
| `text` | `string` | The body as text. |
| `json` | `any \| undefined` | The body as JSON, when it is JSON. |
| `error` | `string \| undefined` | Why it failed. |
| `bytes` | `Uint8Array \| undefined` | The raw response body as a `Uint8Array` when `responseType` is `"bytes"`. Since 1.15. |

### WebSocket service

Client WebSocket connections off the UI thread. Halves: window, app. Since 1.14. Requires capability: `"network"`.

| Member | Type | Description |
| --- | --- | --- |
| `.Connect` | `(url: string, opts?: WsConnectOptions) => WebSocketHandle` | Opens a WebSocket connection to a `ws://` or `wss://` URL. Since 1.14. |

## Notes

- Pass only trusted values to `System.OpenExternal`, `System.OpenPath`, `System.Reveal` and `Process`. Do not forward strings taken from messages or other external input without validating them.
- `Process` needs the `process` capability. `Http` and `WebSocket` need `network`. The official sample targets contract 1.0 and declares none.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#host-services-and-commands (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Capabilities](./capabilities.md)
- [Stored state](./stored-state.md)
- [Host services](./host-apis.md)
