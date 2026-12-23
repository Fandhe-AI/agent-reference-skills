---
source: https://opencode.ai/docs/build/plugins/gui/#capabilities
---

# Capabilities

A plugin gets only the privileged capabilities its `plugin.toml` declares.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/build/plugins/gui/#lay-out-the-folder

```toml title="gui/plugin.toml"
#:schema ../node_modules/@opencode/plugin/gui-experimental/plugin.schema.json
id = "acme"
name = "Acme"
version = "1.0.0"
contract = "1.22"
entry = "init.ts"
description = "Search Acme from a session"
capabilities = ["network"]

[[stores]]
name = "show-spend"
```

A plugin gets only the privileged capabilities its `plugin.toml` declares. Any call that needs an undeclared capability
fails.

| Capability | Allows |
| --- | --- |
| `process` | Spawning local processes |
| `network` | Outbound HTTP and WebSocket connections |
| `workspace-write` | Writing, renaming, and deleting workspace files |
| `terminal` | Creating and controlling workspace terminals (high-impact) |
| `server-write` | Mutating server requests and `session.undo`, `session.redo`, `session.compact`, or `prompt.stop` in `Commands.Run`; implies `server-rpc` (high-impact) |
| `server-rpc` | Calling server plugin RPC methods through `Server.RpcAsync` |
| `servers` | Registering server sources and switching servers |
| `secrets` | Reading and writing credentials in the OS keychain |
| `embeds` | Embedded web views and browser tabs |
| `windows` | Auxiliary plugin windows |
| `microphone` | Capturing audio from the microphone |
| `clipboard-read` | Reading text and images from the clipboard |
| `power` | Keeping the display or system awake |
| `shaders` | Custom desktop WGSL fragment shaders and whole-window `Shaders.SetWindowFilter("window", ...)` (high-impact) |

Before a plugin first runs, the app asks the user to enable it and lists where it came from and the capabilities it asks
for. Approval is tied to the SHA-256 hash of its files, so a changed file asks again. In contract `1.22`, idle dormancy
applies only to bundled plugins; installed plugins stay running while enabled.

## Options / Props

### Capability

A privileged host capability a plugin requests in `plugin.toml` (`capabilities = [...]`). Third-party and package plugins are default-deny and must declare every privileged capability they use.

| Value | Meaning |
| --- | --- |
| `"process"` | Spawn local processes and listen for askpass prompts (`Process`, `Askpass`). Since 1.20. |
| `"network"` | Make outbound HTTP and WebSocket connections (`Http`, `WebSocket`). Since 1.20. |
| `"workspace-write"` | Write, rename, delete, download, or open workspace files externally (`Workspace.WriteFileAsync`, `CreateDirAsync`, `DeleteFileAsync`, `RenameFileAsync`, `SaveDownloadAsync`, `SaveFileAsAsync`, `OpenIn`). Since 1.20. |
| `"terminal"` | Create, attach to, and control workspace terminals (`Terminal`). Since 1.20. |
| `"server-write"` | Send mutating requests to OpenCode servers (`Server.RequestAsync` non-GET/HEAD, `Server.PairAsync`, `Server.RpcAsync`, `Composer.SendAttachment`, and session-mutating `Commands.Run` ids: `session.undo`, `session.redo`, `session.compact`, `prompt.stop`). Since 1.20. |
| `"servers"` | Register server sources and switch connected servers (`ctx.AddServerSource`, `Servers.Connect`). Since 1.20. |
| `"secrets"` | Read, write, and delete credentials in the OS keychain (`Secrets`). Since 1.20. |
| `"embeds"` | Create and control embedded web views and browser tabs (`Embeds`, `Browser`, `Contracts.Use("browser")`). Since 1.20. |
| `"windows"` | Register and control auxiliary plugin windows (`ctx.AddWindow`, `Windows`). Since 1.20. |
| `"microphone"` | Capture audio from the system microphone (`Audio.StartCaptureAsync`). Since 1.20. |
| `"clipboard-read"` | Read content from the system clipboard (`System.ClipboardImageAsync`). Since 1.20. |
| `"power"` | Prevent the display or system from sleeping (`Power`). Since 1.20. |
| `"server-rpc"` | Call server plugin RPC methods (`Server.RpcAsync`). Automatically implied by `server-write` for backwards compatibility. Since 1.22. |
| `"shaders"` | Compile and run custom WGSL fragment shaders (`Shaders.Create`, `Load`, `Release`, `Status`, `SetWindowShader`, and `ui.shader` with `shader`) and attach whole-window `ColorMatrix` filters (`Shaders.SetWindowFilter("window", ...)`). High-impact: an adversarial infinite loop can stall or reset the GPU driver, and a whole-window filter can obscure all window chrome. Since 1.22. |

## Notes

- Changing any file of an installed plugin changes its hash, so the app asks for approval again.
- `System.ClipboardTextAsync` also needs `clipboard-read`, although the `Capability` table names only `System.ClipboardImageAsync`.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#capabilities (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)

## Related

- [Manifest and folder](./define-plugin.md)
- [Run and reload](./loading-and-reload.md)
- [Host services](./host-apis.md)
