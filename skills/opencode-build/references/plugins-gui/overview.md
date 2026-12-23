---
source: https://opencode.ai/docs/build/plugins/gui/
---

# GUI

Build the GUI part of an OpenCode plugin for OpenCode Desktop with a `plugin.toml` manifest.

## Signature / Usage

A GUI plugin adds panels, slots, menus, commands, settings pages, graphics, and native integrations to OpenCode
Desktop. It is the `./gui-experimental` part of a [plugin package](https://opencode.ai/docs/build/plugins/), alone or beside a
[server part](https://opencode.ai/docs/build/plugins/server/) and a [TUI part](https://opencode.ai/docs/build/plugins/cli/).

The GUI plugin API is experimental and may change between releases. The current target is contract `1.22`.

A plugin is a folder with a `plugin.toml` manifest and JavaScript or TypeScript source (`.js`, `.jsx`, `.ts`, or
`.tsx`). On desktop, there is nothing to compile because the app strips types, lowers JSX, and loads the folder
directly.

OpenCode Desktop no longer loads legacy Electron `.cjs` bundles built with `@opencode/plugin/gui`. The server ignores
them and logs a warning. Rewrite the GUI part and point `./gui-experimental` at `./gui/plugin.toml`. There is no
separate export or dual-host mode.

### Define a half

A plugin has a window half, an app half, or both.

| Half | Defined with | Runs | Use it for |
| --- | --- | --- | --- |
| Window | `plugin.defineWindow` in `entry` | Once per window | Panels, slots, menus, pills, dialogs, commands, shaders |
| App | `plugin.defineApp` in `app` | Once per process | Processes, server sources, menu bar items, shared state |

Write the window half in `init.ts` with ESM imports, or in `init.js` with CommonJS.

```ts title="gui/init.ts"
import plugin from "@opencode/plugin"
import ui from "@opencode/ui"

export default plugin.defineWindow((ctx) => {
  const Layout = ctx.GetService("Layout")

  ctx.AddCommand({
    id: "open",
    title: "Acme: Toggle panel",
    bind: "mod+shift+a",
    slash: { name: "acme" },
    run: () => Layout.TogglePanel("main"),
  })

  ctx.AddPanel({
    id: "main",
    title: "Acme",
    render: (_view, props) => ui.text(`Session ${props.sessionId}`, { color: "text-weak" }),
  })
})
```

- Plain `.js` files use CommonJS (`require` and `module.exports`). On desktop, `.ts` and `.tsx` files also support ESM
  `import` and `export default` as well as JSX.
- The `wasm32` web build ships only the bytecode runtime and runs precompiled `.psbc` built-in bundles. It does not
  compile TypeScript or load third-party folders.
- `ctx.GetService("Name")` returns a typed host service such as `Layout`, `Server`, `Workspace`, or `Terminal`.
- `ctx.options` holds the read-only `options` object from the plugin's `opencode.json(c)` entry, or `{}`.
- Every `ctx.Add*` call returns a handle whose contribution is removed automatically when the half stops or reloads.

### Reference

The full API lives in the
[plugin API reference](https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md),
covering every context method, contribution, service, UI node, semantic token, and `plugin.toml` key.

## Notes

- The official pages at v2.6.7 disagree on the contract version: this guide names `1.22` as the current target, while the plugin API reference at the same tag is generated for contract `1.23`. A host still loads a plugin that targets a newer minor version and logs one warning.
- Changed after v2.5.1: the GUI part was a Solid and Electron bundle written with `Plugin.define` from `@opencode/plugin/gui`. That entry point is gone from `@opencode/plugin` 2.6.7. See [Porting from Electron](./porting.md).
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/ (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)

## Related

- [Package](./package.md)
- [Manifest and folder](./define-plugin.md)
- [Contributions](./registries.md)
- [Build UI](./build-ui.md)
- [Host services](./host-apis.md)
