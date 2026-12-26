# Shared plugin options

## Signature / Usage

Every plugin that writes files takes these options, and its options page lists only its defaults for them. `@kubb/plugin-barrel` takes none and reads [`output.barrel`](#outputbarrel). `@kubb/plugin-redoc` takes only `output.path`.

### Less common cases

#### Filters

Schemas follow these rules when filters mix operation and `schemaName` entries:

- Only `schemaName` entries filter schemas by name.
- A `schemaName` entry in `include` also keeps every schema the matched schemas reference, directly or indirectly, so the imports resolve. Add a schema to `exclude` to leave it out.
- A `schemaName` entry in `exclude` also drops the schemas only the excluded schemas reference.
- A `schemaName` entry in `override` also applies to the schemas the matched schemas reference, unless they match an `override` entry themselves.
- An `include` with operation entries and no `schemaName` entry keeps only the schemas those operations use.
- An `include` with only `schemaName` entries generates no operations.

#### Group folders

The resolver's `groupDir(group, value)` picks each file's folder. See [Built-in members](../kit/resolvers.md#built-in-members).

| Group                 | Folder                                                                                           |
| --------------------- | ------------------------------------------------------------------------------------------------ |
| A custom `group.name` | What `group.name` returns. It wins over `type`.                                                  |
| `type: 'tag'`         | The camelCased tag, inside the folders of its OpenAPI 3.2 `parent` tags, such as `animals/cats/` |
| `type: 'path'`        | The first path segment                                                                           |

## Options / Props

### output

Type: `Output`

Where and how the plugin writes files, such as `output: { path: 'models', barrel: { type: 'named' }, banner: '/* eslint-disable */' }`. Default: set by each plugin, such as `{ path: 'types', barrel: { type: 'named' } }` on `@kubb/plugin-ts`.

**`output.path`** — Type: `string` (required)

The plugin's folder or file, resolved inside the root `output.path`. Default: set by each plugin.

**`output.mode`** — Type: `'directory' | 'file'`

How the plugin lays out its files. Default: `'file'` when `output.path` has an extension, `'directory'` otherwise, so set `'directory'` only for a folder name with a dot, such as `'clients.v2'`.

**`output.footer`** — Type: `string | ((meta: BannerMeta) => string)`

Text at the bottom of every generated file, with the same values as [`output.banner`](#outputbanner). Pair `banner: '/* eslint-disable */'` with `footer: '/* eslint-enable */'` to scope a lint disable to each file. Default: none.

#### output.mode

Value `'directory'`:

One file per operation or schema under `output.path`, which [`group`](#group) can split into subfolders.

Value `'file'`:

Everything in one file, so `output.path` needs an extension, such as `'types.ts'`.

> [!WARNING]
> A passed `output` replaces the plugin default whole. Repeat `barrel` in it, or the plugin falls back to the root `output.barrel`, which defaults to `false`.

#### output.barrel

Type: `{ type: 'all' | 'named', nested?: boolean, namespace?: boolean } | false`

How the plugin's `index.ts` files re-export its output. Default: `{ type: 'named' }` in the plugin's default `output`.

Value `'named'`:

Re-exports each symbol by name, for explicit imports and tree-shaking.

Value `'all'`:

Re-exports every file with `export *`.

Value `false`:

Writes no barrel for this plugin and leaves its files out of the root barrel.

See [`@kubb/plugin-barrel` options](../plugins/plugin-barrel.md) for `nested` and `namespace`, and [Barrel rules](../plugins/plugin-barrel.md) for the fallback to the root `output.barrel`.

#### output.banner

Type: `string | ((meta: BannerMeta) => string)`

Text at the top of every generated file, barrels included, such as a license header or `'use server'`. A function returns each file's banner, or `''` for none. Default: the root [`output.defaultBanner`](./configuration.md#outputdefaultbanner).

`BannerMeta` holds the `InputMeta` fields, such as `title` and `version`, plus:

| Field           | Value                                    |
| --------------- | ---------------------------------------- |
| `filePath`      | The full output path                     |
| `baseName`      | The file name, such as `pet.ts`          |
| `isBarrel`      | `true` for an `index.ts` barrel          |
| `isAggregation` | `true` for a group `[dir]/[dir].ts` file |

```typescript
banner: (meta) => (meta.isBarrel || meta.isAggregation ? '' : "'use server'")
```

### group

Type: `{ type: 'tag' | 'path', name?: (context: { group: string }) => string }`

Puts each operation's files in a `{output.path}/{groupName}/` subfolder, such as `src/gen/types/pet/` for `group: { type: 'tag' }`. Default: no grouping.

**`group.type`** — Type: `'tag' | 'path'` (required)

What sets each operation's group.

**`group.name`** — Type: `(context: { group: string }) => string`

Turns the group value into the folder name, also the aggregation file suffix. ``({ group }) => `${group}Api` `` writes `petApi/`. Default: the value in camelCase, so `pet store` becomes `petStore`.

#### group.type

Value `'tag'`:

The operation's first tag, or `default` without tags. See [Group folders](#group-folders) for OpenAPI 3.2 `parent` tags.

Value `'path'`:

The first URL path segment, such as `pet` for `/pet/{petId}`.

> [!IMPORTANT]
> `group` needs [directory output](#outputmode), or the build stops with [`KUBB_INVALID_PLUGIN_OPTIONS`](./diagnostics.md#kubb_invalid_plugin_options).

### include

Type: `Array<Filter>`

Generates only the operations and schemas that match an entry, such as `include: [{ type: 'tag', pattern: 'pet' }]`. Default: everything.

#### How filters match

`include`, [`exclude`](#exclude), and [`override`](#override) entries share one shape: a `type`, and usually a `pattern`. Every type except `schemaName` matches operations.

| `type`        | Tests `pattern` against                                                                      |
| ------------- | -------------------------------------------------------------------------------------------- |
| `tag`         | Each operation tag                                                                           |
| `operationId` | The `operationId`                                                                            |
| `path`        | The full URL path, such as `/pet/{petId}`                                                    |
| `method`      | The HTTP method, ignoring case                                                               |
| `contentType` | Each request body content type                                                               |
| `schemaName`  | The `#/components/schemas` name                                                              |
| `extension`   | No pattern. Matches an `x-*` `key` on the operation, and `value` by strict equality when set |

> [!WARNING]
> A string `pattern` becomes `new RegExp(pattern)`, so `'pet'` also matches `'petType'`. Write `'^pet$'` for an exact match. An invalid regular expression, such as `'('`, fails the run with [`KUBB_INVALID_PLUGIN_OPTIONS`](./diagnostics.md#kubb_invalid_plugin_options) before generation.

`exclude` wins over `include`, and the first matching `override` entry merges its `options` over the plugin options. A `schemaName` entry also affects the schemas the matched ones reference, as [Filters](#filters) lists. `Include` and `Exclude` are deprecated aliases of `Filter`.

```typescript [Type definition]
export type Filter =
  | { type: 'tag' | 'operationId' | 'path' | 'contentType' | 'schemaName'; pattern: string | RegExp }
  | { type: 'method'; pattern: HttpMethod | RegExp }
  | { type: 'extension'; key: `x-${string}`; value?: unknown }
```

### exclude

Type: `Array<Filter>`

Skips every operation or schema that matches an [entry](#how-filters-match), such as `{ type: 'extension', key: 'x-internal', value: true }`. Default: `[]`.

### override

Type: `Array<Override>`

Gives matching operations or schemas other plugin options. Entries match as in [How filters match](#how-filters-match), and only the first match applies. Default: `[]`.

> [!WARNING]
> `options` merges shallowly over the plugin options, so an object option such as `enum` replaces the plugin's value whole. Give it every field.

```typescript [kubb.config.ts]
import { pluginTs } from '@kubb/plugin-ts'

pluginTs({
  override: [{ type: 'tag', pattern: 'admin', options: { output: { path: 'admin' } } }],
})
```

`Override` is `Filter & { options }`, and `options` takes any plugin option except `override`. An `output` there without `mode` reads it from `output.path`.

### resolver

Type: `ResolverInput<Resolver>`

Changes how the plugin names generated files and symbols. Pass a patch, a full resolver, or an array of them, which Kubb merges left to right. Omitted members keep the plugin's behavior. Default: the plugin's resolver.

Every resolver has these members, and a plugin's options page lists its own, such as `param` on `@kubb/plugin-ts`. In a method, `this` is the full resolver, so `this.default.name(name)` reuses the built-in casing. See [Resolvers](../guides/resolver-customization.md) for how a patch layers over the default.

```typescript [Shared members]
type ResolverPatch = {
  name?(name: string): string // the identifier for a name
  file?: {
    name?(node: SchemaNode | OperationNode, exportName?: string): string | undefined // the file name before casing, undefined keeps the default
    baseName?(params: { name: string; extname: string }): string // the file name, extension included
    path?(params: { baseName: string; output: Output }): string // the full path, resolved against the root output.path, which skips the plugin's output.path and group
  }
  imports?(options: ResolveImportsOptions): Array<ImportNode> // the imports for the $ref schemas a node uses
}
```

### macros

Type: `Array<Macro>`

Rewrite AST nodes before the plugin prints them, without forking its templates. Default: `[]`.

Macros run in order, each on the previous output, after the [adapter's `macros`](../adapters/adapter-oas.md). `@kubb/plugin-fetch`, `@kubb/plugin-axios`, and `@kubb/plugin-client` run their built-in macros first. Filters match the rewritten node, so `include` can keep operations a macro tagged.

See [Macros](../guides/macros.md) for a walkthrough, and [`ast.macro`](../kit/ast.md#astmacro) for callbacks and built-in macros.

## Notes

- Migration (5.42 → 5.43): a plugin's `macros` run after the macros set with `adapterOas({ macros })` (5.43.0, #5051).
- Migration (5.20 → 5.40): Operation-based `include` runs after macros, so the schemas of operations whose tags a macro changed are kept (5.29.0, #4833). Invalid `include` / `exclude` / `override` filters fail with `KUBB_INVALID_PLUGIN_OPTIONS` (5.29.0, #4832). A sticky `RegExp` (such as `/pets/y`) now matches every time (5.32.0, #4867). The rules for filters that include `schemaName`, Group folders, and the description of the `output.banner` default come from the docs diff 5.20 → 5.40 (not recorded individually in the changelog). Import `resolver` / `defineMacro` and similar from `kubb/kit` (the old exports from `@kubb/core` are deprecated, see [deprecations](./deprecations.md))
- Migration (5.11 → 5.20): `macroSimplifyUnion` was renamed to `macroDedupeUnion` in 5.16.0 and the old name stays as a deprecated alias until the next major (changelog v5.16.0 / v5.16.1); `macroRenameSchema` was removed from `kubb/kit` in 5.15.2 (copy its source from the macros guide); `ast.defineMacro` is deprecated in 5.18.6 in favor of `defineMacro` from `kubb/kit` (changelog v5.18.6); `output.barrel.namespace` was added in 5.15.0 (changelog v5.15.0)
- Source: https://kubb.dev/docs/5.x/reference/plugin-options (`docs/5.x/reference/plugin-options.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [configuration](./configuration.md)
- [diagnostics](./diagnostics.md)
- [kit-api](./kit-api.md)
- [deprecations](./deprecations.md)
