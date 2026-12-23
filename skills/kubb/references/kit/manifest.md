# Kit: Manifest

`kubb-extension.json` describes an extension package. It sits at the package root and ships on npm. The Kubb registry, `kubb add`, `kubb init`, `kubb update`, and the Studio runner read it.

## Signature / Usage

```json
{
  "$schema": "https://kubb.dev/schemas/kubb-extension.json",
  "kind": "plugin",
  "name": "plugin-example",
  "export": "pluginExample",
  "displayName": "Example",
  "description": "Writes a comment with the HTTP method and path of every operation.",
  "category": "documentation",
  "icon": { "light": "https://example.com/icon.svg" },
  "tags": ["comments", "operations"],
  "docs": "https://github.com/acme/kubb-plugin-example#readme",
  "maintainers": [{ "name": "Acme", "github": "acme" }],
  "compatibility": { "kubb": ">=5.8.3", "node": ">=22" },
  "options": [
    {
      "key": "prefix",
      "path": ["prefix"],
      "label": "Prefix",
      "description": "Text written at the start of every comment.",
      "type": "text"
    }
  ]
}
```

## Fields

| Name | Type | Description |
| --- | --- | --- |
| `$schema` | `string` | `https://kubb.dev/schemas/kubb-extension.json`. Only editors read it. |
| `kind` (required) | `'plugin' \| 'adapter' \| 'parser'` | What the package extends. `kubb add` adds a `plugin` or `parser` to the config and prints the code for an `adapter`. |
| `name` (required) | `string` | The extension's `meta.name`, such as `plugin-zod`, `oas`, or `typescript`. Kubb skips a manifest whose `name` is not shaped like an npm package name: at most 214 characters, with an optional `@scope/`. The name and scope use lowercase letters, digits, `.`, `_`, `~`, and `-`, and start with a letter, digit, or `~`. |
| `export` (required) | `string` | Factory export users call in `kubb.config.ts`, such as `pluginZod`. Must be a JavaScript identifier. |
| `displayName` (required) | `string` | Human-readable name. |
| `description` (required) | `string` | One sentence on what the extension does. |
| `category` | `string` | Category for filtering. The registry replaces it with the reviewer-picked main category. |
| `icon` | `{ light: string; dark?: string }` | Icon URLs; both must use HTTPS. |
| `media` | `Array<string>` | Screenshots or videos, as HTTPS URLs. |
| `tags` | `Array<string>` | Search keywords. |
| `docs` | `string` | Documentation URL, using HTTPS. |
| `maintainers` | `Array<{ name: string; github?: string }>` | People who maintain the extension, shown on its kubb.dev page. |
| `dependencies` | `Array<string>` | The extensions that must be in the same config, such as `["plugin-ts"]`. `kubb init` checks that each one is chosen. At runtime, Kubb checks the plugin's own `dependencies`. |
| `optionalDependencies` | `Array<string>` | The extensions the plugin uses when present, or needs only for some option values, such as `["plugin-faker"]` for `@kubb/plugin-msw` with `parser: 'faker'`. List the runtime `dependencies` marked `optional: true` or picked from the options. `kubb init` does not require them. |
| `provides` | `Array<{ name: string; when?: Record<string, JSONValue> }>` | Capabilities for other extensions, such as `types` from `@kubb/plugin-ts` for client and query plugins. Names use lowercase letters, digits, and single hyphens, start with a letter, and have at most 64 characters. `when` lists option values, by `key`, that must all hold, an unset option counting as its `default`. It cannot be empty, and each key must be an `options` entry, or Kubb skips the extension. Same-`name` entries are alternatives. |
| `requires` | `Array<string>` | Capabilities the extension needs from any other extension, such as `["types"]`. Use it over `dependencies` when more than one extension can fill the need. `kubb init` reports a capability that no chosen plugin provides by default, `kubb add` warns when no plugin in the config provides it, and Studio warns when no enabled extension does. |
| `runtimeDependencies` | `Record<string, string>` | The npm packages the generated code imports, each with the semver range it supports, such as `{ "zod": "^4.0.0" }` for `@kubb/plugin-zod`. `kubb add`, `kubb init`, and `kubb update` install the ones the project lacks. Each key must be an npm package name, and each value a semver range. A tag such as `latest`, a URL, or a `file:`, `npm:`, `workspace:`, or `github:` spec makes the manifest invalid, and Kubb skips the extension. List only libraries the app ships. Leave out test tooling, such as `msw`, `cypress`, or `@playwright/test`, since Kubb installs it into `dependencies`. |
| `compatibility` | `{ kubb?: string; node?: string }` | Semver ranges for Kubb (`@kubb/core`) and Node.js. Any other key makes the manifest invalid, so a typo such as `nodejs` cannot skip a check. `kubb add` and `kubb update` check the ranges before they install. Kubb checks them at runtime through `meta.compatibility`, so import them from the manifest. |
| `role` | `'client' \| 'consumer'` | Plugins only. `client` ships the HTTP client runtime, like `@kubb/plugin-fetch`. `consumer` calls a client but ships none, like `@kubb/plugin-react-query`. `kubb init` and Studio require a client next to a consumer. |
| `beta` | `boolean` | `true` while the extension is in beta: it works, but its options and output can still change in a minor release. kubb.dev and Kubb Studio show a Beta badge next to its name. Remove the field or set `false` once it is stable. |
| `options` | `Array<ExtensionManifestOption>` | The form fields Kubb Studio shows for the extension. See Option entries below. |

Every URL must use HTTPS.

### Option entries

Each `options` entry is one Studio form field that edits the value at `path` in the factory's options.

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `key` | `string` | Yes | A stable key, unique within the manifest, such as `enumType`. |
| `path` | `Array<string>` | Yes | Where the value lives, such as `["enum", "type"]`. No segment may be `__proto__`, `constructor`, or `prototype`. |
| `label` | `string` | Yes | The field label. |
| `type` | `'select' \| 'boolean' \| 'text' \| 'number' \| 'list'` | Yes | The field type. |
| `description` | `string` | No | Help text under the field. |
| `default` | any JSON value | No | The plugin's runtime default, shown when unset. Studio does not write a value equal to it. |
| `choices` | `Array<{ label?: string; value: JSONValue }>` | For `select` | At least one. A `null` value leaves the option unset. A `default` must equal one of them. |
| `trueValue` | any JSON value | No, for `boolean` | The value written for `true`. Defaults to `true`. |
| `falseValue` | any JSON value | No, for `boolean` | The value written for `false`. Defaults to `false`. |
| `item` | any JSON value | No, for `list` | A template for each entry, where every `"$item"` string becomes the entry. Without it, entries are strings. |
| `itemCase` | `'upper'` | No, for `list` | Uppercases each entry before writing it. |

## Validation

| Reader | Checks | On failure |
| --- | --- | --- |
| `kubb add`, `init`, `update`, and the Studio runner | The required fields and their shape, each `maintainers` and `options` entry, extension names in `dependencies` and `optionalDependencies`, each `provides` and `requires` entry, the package names and ranges in `runtimeDependencies`, `role`, `beta`, `compatibility`, unique option keys, and `select` choices and defaults. | The manifest is skipped. |
| The registry | The JSON Schema, unique option keys, `choices` on every `select`, a `select` default that equals one of its choices, a semver range for each `runtimeDependencies` value, and an option for every `when` key in `provides`. | The review pull request lists the problem, and the weekly bump keeps the previous pin. |

To run Kubb's checks in code, call `isExtensionManifest(value)` from `kubb/kit`. `manifestProblems(manifest)` lists a well-formed manifest's option problems, invalid `runtimeDependencies` ranges, and `when` keys that are not options.

### Manifest readers

Studio, `kubb add`, `kubb init`, `kubb update`, and kubb.dev also read these fields:

| Field | Who reads it |
| --- | --- |
| `kind` | Studio builds a form for every kind and lets users switch plugins on and off. |
| `export` | `kubb add` imports it, and the Studio runner calls it. |
| `icon` | Studio shows a generic icon when the manifest has none. |
| `dependencies` | kubb.dev lists them. |
| `runtimeDependencies` | `kubb add`, `kubb init`, and `kubb update` install the ones the project lacks. |

## Import `compatibility` into `meta`

```typescript
import { defineExtension } from 'kubb/kit'
import { compatibility } from '../kubb-extension.json'
import { version } from '../package.json'

export const pluginExampleName = 'plugin-example'

export const pluginExample = defineExtension({
  kind: 'plugin',
  meta: { name: pluginExampleName, version, compatibility },
  setup(options) {
    return options
  },
})
```

## Notes

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. Migration: `provides` / `requires` were added (5.41.0, #4971) and `kubb list` / `kubb search` were removed (5.41.7, #5030); from kubb@5.42.0 `docs/5.x/reference/kit/manifest.md`.
- Source: https://kubb.dev/docs/5.x/reference/kit/manifest (docs/5.x/reference/kit/manifest.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `runtimeDependencies` was added in v5.33.0 (#4902); `beta` in v5.21.2 (#4671); the Studio agent is now called the Studio runner (v5.34.0, #4918). `isExtensionManifest` and `manifestProblems` are exported from `kubb/kit`.
- Readers ignore unknown top-level keys.
- Generation does not read the manifest; at runtime Kubb reads the extension's `meta`. Import only `compatibility` so a bundler leaves the rest (including `options`) out of your build.
- `kubb add` and `kubb update` check `compatibility` before installing.
- Keep `name` as a typed constant: a JSON import widens it to `string`. Named imports from JSON need a bundler that inlines them (such as tsdown). With plain `tsc` and `"module": "NodeNext"`, write the ranges in `meta.compatibility` instead.

## Related

- [Extensions](./extensions.md)
- [Extension docs](./extension-docs.md)
