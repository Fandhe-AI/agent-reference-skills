---
source: https://opencode.ai/docs/build/plugins/gui/#run-and-reload
---

# Run and reload

Where OpenCode Desktop loads GUI plugins from, when it asks for approval, and how it reloads them.

## Signature / Usage

Snippet taken from https://opencode.ai/docs/build/plugins/gui/#package

```jsonc title="opencode.jsonc"
{
  "plugins": ["opencode-acme-plugin"],
}
```

- Saving a file reloads the plugin in place when the app runs with `--plugin-hot`.
- `opencode-desktop --plugin-dir <folder>` runs a plugin folder, or a folder of them, for one launch without asking.
- [**Settings > Extensions > Plugins**](https://opencode.ai/docs/plugins/#desktop) lists the plugin with a switch that turns its GUI off and a
  **Reload** button.
- `opencode-desktop --plugin-index` prints every plugin, where it runs from, its state, and what it contributed.

## Options / Props

### Install locations

| Where | How it runs |
| --- | --- |
| `opencode-desktop --plugin-dir <folder>` | A plugin folder, or a folder of them, for this launch. It runs without asking. |
| `<data>/plugins/<id>/` | Installed for every launch. The first run asks. It can't take a built-in's id. |
| `<config>/plugins-override/<id>/` | Replaces the built-in with the same id. The first run asks. |

`<data>` and `<config>` are `%APPDATA%\rune-opencode` on Windows and `~/Library/Application Support/rune-opencode` on macOS; Linux follows XDG.

### Trust

**Trust & capabilities.** Third-party installed and package plugins are default-deny and only receive the privileged capabilities declared in `plugin.toml` (`capabilities = [...]`); built-in admin APIs (`Updater`, `Plugins.UpdateAsync`, `Plugins.CheckUpdatesAsync`) stay reserved for built-in plugins. Before an installed, package, or overriding plugin first runs, the app asks *Enable plugin "<name>"?* and lists its source provenance and exact requested capabilities. The answer holds for the plugin's files as they are: the app remembers their SHA-256, and a changed file asks again, also when you reload the plugin after editing it. The plugin runs once the answer is saved, so a crash can't run it under an OK the app then forgets. *Not now* asks again on the next launch. Turning the plugin off in Settings forgets the OK: turning it on asks again.

### Reload

**Reload.** Saving a file reloads the plugin in place in a development build, or in any build started with `--plugin-hot`. Settings › Extensions › Plugins also has Reload, and a switch that turns the plugin off.

## Notes

- `--plugin-dir` skips the approval prompt. Use it only for folders whose code you trust.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#run-and-reload (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/writing-a-plugin.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Package](./package.md)
- [Capabilities](./capabilities.md)
