---
source: https://opencode.ai/docs/build/plugins/gui/#porting-from-electron
---

# Porting from Electron

Rewrite a legacy Electron GUI plugin (`@opencode/plugin/gui`) for the desktop API.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/build/plugins/gui/#package

```json title="package.json"
{
  "name": "opencode-acme-plugin",
  "type": "module",
  "exports": {
    ".": "./src/index.ts",
    "./tui": "./src/tui.tsx",
    "./gui-experimental": "./gui/plugin.toml"
  },
  "files": ["src", "gui"],
  "dependencies": {
    "@opencode/plugin": "latest"
  }
}
```

Legacy `@opencode/plugin/gui` exports map to the desktop API as shown below.

| Legacy Electron | OpenCode Desktop |
| --- | --- |
| `./gui-experimental` (`.cjs`) | Point `./gui-experimental` at `./gui/plugin.toml` |
| `Plugin.define` | `plugin.defineWindow` in `entry` and `plugin.defineApp` in `app` |
| `Registry.define` | `Contracts.Register`, `Contracts.List`, `Contracts.RegistryChanged` |
| `Slot`, `Panel`, `Command` | `ctx.AddSlot`, `ctx.AddPanel`, `ctx.AddCommand` |
| `MenuItem`, `MenubarItem` | `ctx.AddMenuItem`, `ctx.AddMenubarItem` |
| `TitlebarItem`, `ComposerPill` | `ctx.AddTitlebarItem`, `ctx.AddComposerPill` |
| `CodeBlock`, `SettingsPage` | `ctx.AddCodeBlock`, `ctx.AddSettingsPage` |
| `LinkHandler`, `Server`, `Theme` | `ctx.AddLinkHandler`, `ctx.AddServerSource`, `ctx.AddTheme` |
| `FileViewer` | `ctx.AddFileViewer` |
| `Style` (CSS injection) | Semantic tokens, `ui.frame`, `ui.canvas`, `ColorMatrix` filters, WGSL `Shaders` |
| `Ipc.define` | `app` half with `Contracts.Provide` and `Contracts.Use` |
| `ctx.embeds`, `ctx.use(Browser)` | `Embeds`, `Contracts.Use("browser")` |
| `ctx.dialogs`, `toast`, `attention` | `Dialog`, `Toast`, `Notifications`, `App.SetBadge` |
| `ctx.storage` | `Store.Value`, `Store.SessionValue`, `Store.Memory`, `App.*DataFileAsync` |
| `ctx.desktop`, `screen.*` | `App`, `System`, `Windows.Displays`, `Windows.ParentBounds`, `Theme.Scheme` |

## Notes

- OpenCode Desktop no longer loads legacy Electron `.cjs` bundles. The server ignores them and logs a warning. There is no separate export or dual-host mode.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#porting-from-electron (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [GUI](./overview.md)
- [Contributions](./registries.md)
- [Contracts and registries](./contracts-and-tokens.md)
