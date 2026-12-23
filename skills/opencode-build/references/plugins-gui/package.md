---
source: https://opencode.ai/docs/build/plugins/gui/#package
---

# Package

Ship the GUI as a folder that the `./gui-experimental` export of a plugin package points at.

## Signature / Usage

Point `./gui-experimental` at the folder's `plugin.toml`, and publish the folder through `files`.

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

Users install it like any other plugin, with no separate GUI step.

```jsonc title="opencode.jsonc"
{
  "plugins": ["opencode-acme-plugin"],
}
```

- The export must resolve to a file named `plugin.toml`. Anything else is ignored.
- A local plugin directory without `exports` loads the `plugin.toml` at its root.
- OpenCode Desktop picks up GUI plugins from global and active local project `opencode.json(c)` files on its own server,
  plus `~/.config/opencode/plugins`, `<data>/plugins`, and the shared `rune-opencode/plugins` folder. See
  [Configure plugins](https://opencode.ai/docs/plugins/#desktop).

## Notes

- `<data>` is `%APPDATA%\rune-opencode` on Windows and `~/Library/Application Support/rune-opencode` on macOS; Linux follows XDG.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#package (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/writing-a-plugin.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Manifest and folder](./define-plugin.md)
- [Run and reload](./loading-and-reload.md)
