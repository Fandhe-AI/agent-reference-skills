---
source: https://opencode.ai/docs/build/plugins/gui/
---

# GUI Plugin Command

Register a command in OpenCode Desktop from the `./gui-experimental` part and call the server part over RPC.

Point the package export at the manifest (`"./gui-experimental": "./gui/plugin.toml"`), and describe the plugin there.

Adapted (not in the official docs): the manifest of the GUI guide, with `entry` set to `init.js` and the `server-rpc` capability that the RPC call needs.

```toml title="gui/plugin.toml"
#:schema ../node_modules/@opencode/plugin/gui-experimental/plugin.schema.json
id = "acme"
name = "Acme"
version = "1.0.0"
contract = "1.22"
entry = "init.js"
description = "Search Acme from a session"
capabilities = ["server-rpc"]
```

Define the window half. OpenCode Desktop loads the source directly, so there is no build step:

```js title="gui/init.js"
const plugin = require("@opencode/plugin")

module.exports = plugin.defineWindow((ctx) => {
  const Server = ctx.GetService("Server")

  ctx.AddCommand({
    id: "search",
    title: "Search Acme",
    run: async () => {
      const res = await Server.RpcAsync("acme", "search", { query: "hello" })
      if (res.ok) console.log(res.json)
    },
  })
})
```

Run the folder for one launch:

```sh
opencode-desktop --plugin-dir <folder>
```

## Notes

- Adapted because the manifest of the guide names `init.ts`, `network` and a store, which this sample does not use.
- The GUI plugin API is experimental; the export name `./gui-experimental` says so.
- The window half runs once per window. Put processes, server sources and shared state in an app half (`plugin.defineApp` in the file that `app` names).
- The host publishes the command as `<plugin id>.<command id>`, here `acme.search`.
- `--plugin-dir` runs the plugin without the approval prompt. Use it only for folders whose code you trust.
- This sample assumes a server part with the RPC id `acme` and a `search` method (see the RPC sample).
- Source: https://opencode.ai/docs/build/plugins/gui/ and https://opencode.ai/docs/build/plugins/rpc/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
