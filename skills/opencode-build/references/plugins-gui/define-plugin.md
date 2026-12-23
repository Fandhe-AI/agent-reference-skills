---
source: https://opencode.ai/docs/build/plugins/gui/#lay-out-the-folder
---

# Manifest and folder

A GUI plugin is one folder with a `plugin.toml` manifest, source files, and optional shaders, translations and icons.

## Signature / Usage

Keep the manifest, source files, optional shaders, translations, and SVG icons in one folder.

```text
gui/
├── plugin.toml
├── init.ts         Window half
├── app.js          App half (optional)
├── helpers.ts      A local module
├── crt.wgsl        A fragment shader (optional)
├── locales/en.json
└── icons/logo.svg
```

Describe the plugin in `plugin.toml`.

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

- `id` uses lowercase letters, digits, and hyphens. It prefixes commands as `<id>.<command>`.
- `contract` is the contract version the plugin targets, written as `MAJOR.MINOR`. A 1.x host runs earlier 1.x plugins.
- `entry` is the window half's module. It defaults to `init.js`.
- `app` is the optional app half's module, such as `app = "app.js"`.
- `capabilities` lists the privileged capabilities the plugin asks for. See [Capabilities](./capabilities.md).
- `os` limits the plugin to specific operating systems. Omit it to run everywhere.
- `channels` limits the plugin to specific release channels. Omit it to run on all channels.
- `[[stores]]` names the persistent stores the plugin keeps. See [Keep state](./stored-state.md).
- `#:schema` enables completion and validation in TOML editors.

The app reads only `plugin.toml`, `*.js`, `*.jsx`, `*.ts`, `*.tsx`, `*.json`, `*.html`, `*.css`, `*.wgsl`, and
`icons/**/*.svg` up to three folders deep. It never loads native binaries from a plugin folder. Refer to custom icons as
`<id>:<name>`, or just `<name>` inside your own plugin.

```ts
ui.icon("acme:logo", { size: 16 })
```

## Options / Props

### plugin.toml

plugin.toml: a plugin folder's manifest. Editors validate it with `plugin.schema.json` from the `@opencode/plugin` package: add the `#:schema` line of the example above as its first line.

| Key | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | yes | The plugin's id: lowercase letters, digits and hyphens. It prefixes commands (`<id>.<command>`) and contracts. |
| `name` | `string` | yes | The display name. |
| `version` | `string` | yes | The plugin's own version, as semver. |
| `contract` | `string` | yes | The contract version the plugin targets, such as `"1.0"`. |
| `description` | `string` | no | One sentence about what the plugin adds. |
| `entry` | `string` | no | The window half's module, relative to the plugin folder. Defaults to `"init.js"`. |
| `app` | `string` | no | The app half's module, such as `"app.js"`. Omit it for a plugin with no app half. |
| `os` | array of `Platform` | no | The platforms it runs on. Omit it for all. |
| `channels` | array of `Channel` | no | The app channels it loads in. Omit it for all. |
| `capabilities` | array of `Capability` | no | Privileged host capabilities this plugin requests. Third-party and package plugins are default-deny and must declare every privileged capability they call. |
| `authors` | `string[]` | no | Its authors. |
| `homepage` | `string` | no | Its homepage. |
| `license` | `string` | no | An SPDX license expression. |
| `stores` | `table[]` | no | The stores it uses, by name and scope. Every store of a plugin is in memory before its setup runs, declared or not; the list documents them. |
| `stores.name` | `string` | yes | The name passed to `Store.Value` or `Store.SessionValue`. |
| `stores.scope` | `StoreScope` | no | One value for the app, or one per session. Defaults to `"global"`. |
| `settings_search` | `table[]` | no | Settings search entries found without loading the plugin. |
| `settings_search.id` | `string` | yes | The `ui.settingsRow` id search reveals. |
| `settings_search.page` | `string` | yes | The page: `plugins`, a host page, or one of this plugin's settings pages. |
| `settings_search.title` | `string` | yes | The title in search results. |
| `settings_search.description` | `string` | no | Its second line. |
| `settings_search.keywords` | `string` | no | More words search matches. |

### Contract versions

- Minor versions (1.1, 1.2, …) only add: new optional properties on `ui.*` nodes and specs, new semantic tokens (each with a 1.0 fallback token), new services, methods, signals, contribution kinds and enum values. A plugin that targets 1.0 runs unchanged on every 1.x host.
- A host runs a plugin whose contract has the same major version. When the plugin targets a newer minor version than the host, the host still loads it and logs one warning in the console.
- Unknown optional keys in a `ui.*` props object or a spec object log one warning per key in the console and fall back to the default. They never throw an error.
- A deprecated property, method or token carries `@deprecated` in opencode.d.ts and in the docs, and keeps working for the whole 1.x line. Only contract 2.0 can remove it.
- Names never change meaning within a major version: a token, enum value or method keeps its behavior and its type.

### Platform

The operating system the host runs on.

| Value | Meaning |
| --- | --- |
| `"windows"` | Windows. |
| `"macos"` | macOS. |
| `"linux"` | Linux. |
| `"web"` | A browser host. |

### Channel

The app build's release channel.

| Value | Meaning |
| --- | --- |
| `"local"` | A development build. |
| `"dev"` | A dev release build. |
| `"beta"` | A beta build. |
| `"prod"` | A production build. |

### StoreScope

What a declared store keeps a value for.

| Value | Meaning |
| --- | --- |
| `"global"` | One value for the whole app. |
| `"session"` | One value per session. |

## Notes

- Adapted from the API reference: it gives `#:schema ../plugin.schema.json`, the path inside the OpenCode repository. A plugin in its own package uses `../node_modules/@opencode/plugin/gui-experimental/plugin.schema.json`, as in the GUI guide.
- Every store is in memory before setup runs, declared or not; the `[[stores]]` list documents them.
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#lay-out-the-folder (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [GUI](./overview.md)
- [Capabilities](./capabilities.md)
- [Icons](./icons.md)
- [Stored state](./stored-state.md)
