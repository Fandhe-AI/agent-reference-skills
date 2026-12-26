# Kit: Manifest

## Signature / Usage

`kubb-extension.json`, at the package root, describes an extension to the [registry](https://kubb.dev/extensions), [`kubb add`](../commands/add.md), [`init`](../commands/init.md), [`update`](../commands/update.md), and the [Studio](../commands/studio.md#plugins-in-studio) runner. Generation reads the extension's [`meta`](./extensions.md#meta) instead. [Publish a plugin](../guides/publish-a-plugin.md) walks through adding one.

```json [kubb-extension.json]
{
  "$schema": "https://kubb.dev/schemas/kubb-extension.json",
  "kind": "plugin",
  "name": "plugin-example",
  "export": "pluginExample",
  "displayName": "Example",
  "description": "Writes a comment with the HTTP method and path of every operation.",
  "maintainers": [{ "name": "Acme", "github": "acme" }],
  "compatibility": { "kubb": ">=5.8.3", "node": ">=22" }
}
```

### Fields

Readers ignore unknown top-level keys, and every URL must use HTTPS.

#### `$schema`

Type: `string`

[`https://kubb.dev/schemas/kubb-extension.json`](https://kubb.dev/schemas/kubb-extension.json), for editor validation and completion.

#### `kind`

Type: `'plugin' | 'adapter' | 'parser'` (required)

`kubb add` adds a `plugin` or `parser` to the config, and prints the code for an `adapter`.

#### `name`

Type: `string` (required)

The extension's `meta.name`, such as `plugin-zod` or `oas`, shaped like an npm package name: at most 214 characters, an optional `@scope/`, and lowercase letters, digits, `.`, `_`, `~`, and `-`, starting with a letter, digit, or `~`.

#### `export`

Type: `string` (required)

The factory identifier users call in `kubb.config.ts`, such as `pluginZod`. `kubb add` imports it, and the Studio runner calls it.

#### `displayName`

Type: `string` (required)

Human-readable, such as `Zod`.

#### `description`

Type: `string` (required)

One sentence on what the extension does.

#### `category`

Type: `string`

A filter category, such as `validation`. The registry replaces it with the reviewer's pick.

#### `icon`

Type: `{ light: string; dark?: string }`

Icons for light and dark backgrounds. Without one, Studio shows a generic icon.

#### `media`

Type: `Array<string>`

Screenshots or videos.

#### `tags`

Type: `Array<string>`

Search keywords.

#### `docs`

Type: `string`

The documentation URL.

#### `maintainers`

Type: `Array<{ name: string; github?: string }>`

Shown on the kubb.dev page.

#### `dependencies`

Type: `Array<string>`

Extensions that must be in the same config, such as `["plugin-ts"]`, checked by `kubb init` and listed on kubb.dev. At runtime, Kubb checks the plugin's own [`dependencies`](./extensions.md#dependencies).

#### `optionalDependencies`

Type: `Array<string>`

The runtime `dependencies` marked `optional: true` or picked from options, such as `["plugin-faker"]` for `@kubb/plugin-msw` with `parser: 'faker'`. `kubb init` does not require them.

#### `provides`

Type: `Array<{ name: string; when?: Record<string, JSONValue> }>`

Capabilities for other extensions, such as `types` from `@kubb/plugin-ts` for client and query plugins. Names use lowercase letters, digits, and single hyphens, start with a letter, and have at most 64 characters.

`when` lists option values, by `key`, that must all hold, an unset option counting as its `default`. It cannot be empty, and each key must be an `options` entry, or Kubb skips the extension. Same-`name` entries are alternatives.

```json
"provides": [{ "name": "types", "when": { "inferred": true } }]
```

#### `requires`

Type: `Array<string>`

Capabilities the extension needs from any other extension, such as `["types"]`. Use it over `dependencies` when more than one extension can fill the need. Each name follows the same format as in `provides`. `kubb init` reports a capability that no chosen plugin provides by default, `kubb add` warns when no plugin in the config provides it, and Studio warns when no enabled extension does.

#### `runtimeDependencies`

Type: `Record<string, string>`

npm packages the generated code imports, with the semver range each supports, such as `{ "zod": "^4.0.0" }`. [`kubb add`](../commands/add.md#runtime-libraries), [`init`](../commands/init.md), and [`update`](../commands/update.md) install the missing ones. A tag such as `latest`, a URL, or a `file:`, `npm:`, `workspace:`, or `github:` spec makes the manifest invalid. Leave out test tooling, such as `msw` or `cypress`, since Kubb installs these into `dependencies`.

#### `compatibility`

Type: `{ kubb?: string; node?: string }`

Semver ranges for `@kubb/core` and Node.js. Any other key, such as a typo like `nodejs`, makes the manifest invalid. `kubb add` and `kubb update` check them before installing, and Kubb checks them at runtime through `meta.compatibility`, so [import them from the manifest](#import-compatibility-into-meta).

#### `role`

Type: `'client' | 'consumer'`

Plugins only. `client` ships the HTTP client runtime, like `@kubb/plugin-fetch`. `consumer` calls a client but ships none, like `@kubb/plugin-react-query`. `kubb init` and Studio require a client next to a consumer.

#### `beta`

Type: `boolean`

`true` while options and output can change in a minor release, shown as a Beta badge on kubb.dev and in Studio.

#### `options`

Type: `Array<ExtensionManifestOption>`

The [form fields](#option-entries) Studio shows. Studio builds a form for every kind and lets users toggle plugins.

### Import `compatibility` into `meta`

Import only `compatibility` into `meta`, so the ranges live in one file and a bundler drops the rest. Keep `name` a typed constant, since a JSON import widens it to `string`.

```typescript [src/plugin.ts]
import { defineExtension } from 'kubb/kit'
import { compatibility } from '../kubb-extension.json'
import { version } from '../package.json'

export const pluginExampleName = 'plugin-example'

export const pluginExample = defineExtension({
  kind: 'plugin',
  meta: { name: pluginExampleName, version, compatibility },
  // ...
})
```

> [!WARNING]
> Named JSON imports need a bundler that inlines them, such as tsdown. With plain `tsc` and `"module": "NodeNext"`, write the ranges in `meta.compatibility` instead.

### Manifest validation

Kubb skips an invalid manifest. In code, `isExtensionManifest(value)` from `kubb/kit` runs Kubb's checks, and `manifestProblems(manifest)` lists a well-formed manifest's option problems, invalid `runtimeDependencies` ranges, and `when` keys that are not options.

| Reader                                              | Checks                                                                                                                                                                                                                                                                                                                          | On failure                                                                             |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `kubb add`, `init`, `update`, and the Studio runner | The required fields and their shape, each `maintainers` and `options` entry, extension names in `dependencies` and `optionalDependencies`, each `provides` and `requires` entry, the package names and ranges in `runtimeDependencies`, `role`, `beta`, `compatibility`, unique option keys, and `select` choices and defaults. | The manifest is skipped.                                                               |
| The registry                                        | The JSON Schema, unique option keys, `choices` on every `select`, a `select` default that equals one of its choices, a semver range for each `runtimeDependencies` value, and an option for every `when` key in `provides`.                                                                                                     | The review pull request lists the problem, and the weekly bump keeps the previous pin. |

## Options / Props

### Option entries

Each entry is a Studio form field editing the value at `path` in the factory's options.

| Field         | Type                                                    | Required          | Description                                                                                            |
| ------------- | ------------------------------------------------------- | ----------------- | ------------------------------------------------------------------------------------------------------ |
| `key`         | `string`                                                | Yes               | Stable, unique key, such as `enumType`.                                                                |
| `path`        | `Array<string>`                                         | Yes               | Where the value lives, such as `["enum", "type"]`, without `__proto__`, `constructor`, or `prototype`. |
| `label`       | `string`                                                | Yes               | The field label.                                                                                       |
| `type`        | `'select' \| 'boolean' \| 'text' \| 'number' \| 'list'` | Yes               | The field type.                                                                                        |
| `description` | `string`                                                | No                | Help text below the field.                                                                             |
| `default`     | any JSON value                                          | No                | Runtime default, shown when unset. Studio never writes a value equal to it.                            |
| `choices`     | `Array<{ label?: string; value: JSONValue }>`           | For `select`      | At least one. `null` leaves the option unset. A `default` must equal one.                              |
| `trueValue`   | any JSON value                                          | No, for `boolean` | Written for `true`. Defaults to `true`.                                                                |
| `falseValue`  | any JSON value                                          | No, for `boolean` | Written for `false`. Defaults to `false`.                                                              |
| `item`        | any JSON value                                          | No, for `list`    | A template per entry, where each `"$item"` string becomes the entry. Without it, entries are strings.  |
| `itemCase`    | `'upper'`                                               | No, for `list`    | Uppercases each entry.                                                                                 |

## Notes

- Migration (5.40 → 5.42): `provides` / `requires` were added (5.41.0, #4971) and `kubb list` / `kubb search` were removed (5.41.7, #5030).
- Migration (5.20 → 5.40): `runtimeDependencies` was added in v5.33.0 (#4902); `beta` in v5.21.2 (#4671); the Studio agent is now called the Studio runner (v5.34.0, #4918). `isExtensionManifest` and `manifestProblems` are exported from `kubb/kit`.
- Source: https://kubb.dev/docs/5.x/reference/kit/manifest (`docs/5.x/reference/kit/manifest.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Extensions](./extensions.md)
- [Extension docs](./extension-docs.md)
