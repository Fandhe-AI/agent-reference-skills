# Kit: Extensions

## Signature / Usage

`defineExtension` from `kubb/kit` defines a plugin, an adapter, or a parser, and returns a factory the config calls with the user's options.

### `defineExtension`

`kind` picks the type of extension, and the other definition fields follow from it:

|                   | [Plugin](./plugins.md)                                                 | [Adapter](./adapters.md)                         | [Parser](./parsers.md) |
| ----------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | ----------------------------------------- |
| `kind`            | `'plugin'`                                                                                | `'adapter'`                                                         | `'parser'`                                |
| Config field      | `plugins`                                                                                 | `adapter`                                                           | `parsers`                                 |
| Definition fields | `meta`, `setup`, `dependencies`, `enforce`, `hooks`                                       | `meta`, `setup`, `build`                                            | `meta`, `build`                           |
| Receives          | The user's options and the [setup context](./plugins.md#setup-context) | `setup` gets the user's options. `build` gets what `setup` returns. | The user's options, or `{}`               |
| Returns           | The resolved options, from `setup`                                                        | The document and its methods, from `build`                          | The parser methods, from `build`          |
| Runs              | Once per build, after the adapter                                                         | First                                                               | Last, as Kubb writes each file            |

### `dependencies`

Only plugins take `dependencies`: the plugins one builds on, keyed by `meta.name`. Kubb runs them first.

```typescript [plugin-example.ts]
dependencies: {
  'plugin-ts': { version: '>=5.0.0' },
  'plugin-zod': { optional: true },
},
```

| Entry field | Type      | Description                                                                                      |
| ----------- | --------- | ------------------------------------------------------------------------------------------------ |
| `version`   | `string`  | Semver range the dependency's `meta.version` must satisfy, if it has one.                        |
| `optional`  | `boolean` | When `true`, a missing plugin is skipped, and an installed one still gets its `version` checked. |

Kubb checks the record before any plugin runs:

| Problem                                       | Result                                                                                                    |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------- |
| A required entry is missing from the config   | Fails with [`KUBB_MISSING_DEPENDENCY`](../reference/diagnostics.md#kubb_missing_dependency)           |
| A `meta.version` is outside the entry's range | Fails with [`KUBB_INCOMPATIBLE_DEPENDENCY`](../reference/diagnostics.md#kubb_incompatible_dependency) |
| The dependencies form a cycle                 | Fails with [`KUBB_INVALID_PLUGIN_OPTIONS`](../reference/diagnostics.md#kubb_invalid_plugin_options)   |

To pick dependencies from the user's options, pass a function. It receives the options and `{ config }`:

```typescript
dependencies: (options) => ({ 'plugin-ts': {}, ...(options.parser === 'faker' ? { 'plugin-faker': {} } : {}) }),
```

[Array dependencies](#array-dependencies) covers the older array form.

### Factory statics

Every factory carries `kind` and `meta`, so a tool can read them without calling the factory, as in `pluginExample.meta.name`. The extension the factory returns gets `name` (from `meta.name`), `meta`, and the user's raw `options`.

### Less common cases

#### Array dependencies

A plugin can still declare [`dependencies`](#dependencies) as an array, such as `dependencies: ['plugin-ts']`. It sets the order like the record, but skips a missing plugin without `KUBB_MISSING_DEPENDENCY` and checks no versions. Use the record form to fail before any plugin runs.

#### Hand-written extensions

A plugin or parser object written by hand, not returned by a factory, needs a `meta`. Kubb checks `meta.compatibility` only when `meta` is set.

- A plugin object with neither `meta` nor `name` fails with [`KUBB_INVALID_PLUGIN_OPTIONS`](../reference/diagnostics.md#kubb_invalid_plugin_options). With only `name`, Kubb uses `{ name }` as its `meta`.

## Options / Props

### `meta`

`meta` holds the extension's identity. Kubb reads `name` and `compatibility` at runtime, and Studio, the registry, and kubb.dev read the rest.

```typescript [plugin-example.ts]
meta: { name: 'plugin-example', version: '1.0.0', compatibility: { kubb: '>=5.7.0', node: '>=22' } },
```

| Field           | Type                               | Description                                                                                    |
| --------------- | ---------------------------------- | ---------------------------------------------------------------------------------------------- |
| `name`          | `string`                           | Required. Unique name, such as `'plugin-ts'`.                                                  |
| `version`       | `string`                           | Package version. [Dependents](#dependencies) check their range against it.                     |
| `compatibility` | `{ kubb?: string; node?: string }` | Semver ranges for `@kubb/core` and Node.js. See [Compatibility checks](#compatibility-checks). |
| `issues`        | `string`                           | Issue tracker URL. Kubb prints it as the `report:` link when the extension crashes.            |

`displayName`, `description`, `category`, `icon`, `media`, `tags`, and `docs` match the [manifest fields](./manifest.md#fields). Import `version` from `package.json` and `compatibility` from `kubb-extension.json`, so each lives in one file, as [Import `compatibility` into `meta`](./manifest.md#import-compatibility-into-meta) shows.

#### Compatibility checks

Before any plugin runs, Kubb checks each extension's `meta.compatibility` against the running `@kubb/core` and Node.js. A mismatch fails with [`KUBB_INCOMPATIBLE_EXTENSION`](../reference/diagnostics.md#kubb_incompatible_extension). `kubb add` checks the ranges before it installs. Prereleases compare like releases, and a canary build (`0.0.0-canary-*`) skips the `kubb` range.

## Notes

- Migration (5.20 → 5.40): the 5.40 page adds a table of the three kinds (config field `plugins` / `adapter` / `parsers`, definition fields, when each runs: adapter first, plugins once per build after the adapter, parsers last as Kubb writes each file) and a `meta.name` description without the earlier "plugin's own `name` is deprecated" wording. `kubb add` checks the compatibility ranges before it installs, and a canary build (`0.0.0-canary-*`) skips the `kubb` range. `dependencies` that form a cycle fail with `KUBB_INVALID_PLUGIN_OPTIONS`. A plugin object with neither `meta` nor `name` also fails with `KUBB_INVALID_PLUGIN_OPTIONS`; with only `name`, Kubb uses `{ name }` as its `meta`.
- Source: https://kubb.dev/docs/5.x/reference/kit/extensions (`docs/5.x/reference/kit/extensions.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Plugins](./plugins.md)
- [Adapters](./adapters.md)
- [Parsers](./parsers.md)
- [Manifest](./manifest.md)
