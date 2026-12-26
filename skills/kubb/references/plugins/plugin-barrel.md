# @kubb/plugin-barrel

## Signature / Usage

The Barrel plugin writes `index.ts` files that re-export the generated code, so you import everything from one entry point.

It writes a barrel in every folder of each plugin output that has a barrel setting, plus a root barrel when you set `output.barrel` on `defineConfig`.

### Setup

No setup is needed. `defineConfig` adds `pluginBarrel()` to `plugins` when it is missing. Generator plugins such as `pluginTs()` turn on their barrels in their default `output`. A plugin without its own `output.barrel` inherits the root setting.

### Options worth knowing

`pluginBarrel()` takes no arguments. Configure it with `output.barrel`, on `defineConfig` or on one plugin.

| Setting                                                                              | Default  | What it does                                                                                         |
| ------------------------------------------------------------------------------------ | -------- | ---------------------------------------------------------------------------------------------------- |
| [`type`](#type)           | Required | `'named'` re-exports each symbol by name, which suits tree-shaking. `'all'` writes `export *`.       |
| [`nested`](#nested)       | `false`  | Plugin only. Each barrel re-exports only its own folder and the barrels below it.                    |
| [`namespace`](#namespace) | `false`  | Plugin only. Turns on nested barrels and adds a named namespace per subfolder, such as `PetService`. |
| `false`                                                                              |          | On a plugin, writes no barrel and leaves the plugin's files out of the root barrel.                  |

> [!WARNING]
> Passing your own `output` to a plugin replaces its default `barrel: { type: 'named' }`, so the plugin falls back to the root setting.

With [`shared`](../reference/configuration.md#shared), barrels also re-export the shared schemas a config defines, and the shared directory gets none.

See [Barrel rules](#which-barrel-setting-applies).

### Example

This config writes a root `src/gen/index.ts` that re-exports the generated types by name.

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', barrel: { type: 'named' } },
  plugins: [pluginTs()],
})
```

```typescript [src/gen/index.ts]
export type { Category } from './types/Category'
export { petStatusEnum } from './types/Pet'
export type { Pet, PetStatusEnumKey } from './types/Pet'
```

### Barrel rules

Which barrel setting applies to each plugin, when a plugin gets no barrel, and what each `index.ts` re-exports.

### Which barrel setting applies

The Barrel plugin runs after every other plugin, so each barrel sees the final set of files. For each plugin, Kubb reads its `output.barrel` first, then the root [`output.barrel`](../reference/configuration.md#outputbarrel), then `false`.

- The root `output.barrel` accepts only `type`, so it is always flat.
- Passing your own `output` to a plugin replaces its default `barrel: { type: 'named' }`, so the plugin falls back to the root setting.

| Root `output.barrel` | Plugin `output.barrel`                                                         | Plugin barrels               | Root barrel                      |
| -------------------- | ------------------------------------------------------------------------------ | ---------------------------- | -------------------------------- |
| `false` (default)    | Plugin default `{ type: 'named' }`                                             | Yes                          | No                               |
| `false` (default)    | Replaced by your own `output`, as in `pluginTs({ output: { path: 'types' } })` | No                           | No                               |
| `{ type }`           | Unset                                                                          | Yes, with the root `type`    | Yes                              |
| `{ type }`           | `{ type, … }`                                                                  | Yes, with the plugin setting | Yes                              |
| `{ type }`           | `false`                                                                        | No                           | Yes, without this plugin's files |

### When a plugin gets no barrel

| Case                                                            | Result                                                                                                                               |
| --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `output.mode: 'file'`                                           | The root barrel re-exports the single file directly.                                                                                 |
| The plugin writes to the output root, with no own `output.path` | The root barrel picks up its files.                                                                                                  |
| `output.path` resolves outside the root `output.path`           | With a directory barrel, the build fails with `KUBB_PATH_TRAVERSAL`. With `barrel: false` or `mode: 'file'`, Kubb does not check it. |

### What goes into a barrel

- Every `.ts`, `.tsx`, `.js`, and `.jsx` file below the folder, sorted by name. Other `index.ts` files are not re-exported as leaves.
- The barrel file is always `index.ts`.
- With `type: 'named'`, a file without sources is re-exported whole.
- With `type: 'all'`, a file whose sources are all marked as not indexable is left out.
- With `nested`, a subfolder barrel is always chained with `export *`, also for `type: 'named'`, because the child barrel already lists the names.

A plugin's barrels get its `output.banner` and `output.footer` only when the plugin sets them, and never the default "Generated by Kubb" notice. The root barrel gets neither.

### Namespaces for tag groups

[`namespace`](#namespace) exposes each immediate subfolder as a named namespace, next to its standalone exports. With tag [`group`](../reference/plugin-options.md#group)s, each group becomes a named service.

- A namespace takes the PascalCase folder name. A name that does not start with a letter gets an `_` prefix, and a name with no letters or digits becomes `_`.
- An enabled root barrel forwards the namespaces too.
- Editors can offer auto-imports for these namespaces when the generated files belong to the TypeScript project.

For a config with tag-grouped fetch clients and React Query, see the [`namespace` example](#namespace).

## Options / Props

`pluginBarrel()` takes no arguments. Configure it with `output.barrel` on `defineConfig` or on one plugin.

`output.barrel` on `defineConfig` sets the root barrel and the default every plugin inherits. On a plugin, it overrides that plugin's barrels. [Shared plugin options](../reference/plugin-options.md#outputbarrel) summarize the plugin-level setting.

| Option                                             | Purpose                                                         | Default                                                         |
| -------------------------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------- |
| [`output.barrel`](#outputbarrel) on `defineConfig` | Root barrel, and the value plugins inherit.                     | `false`                                                         |
| [`output.barrel`](#outputbarrel) on a plugin       | That plugin's barrels.                                          | `{ type: 'named' }` in each generator plugin's default `output` |
| ↳ [`output.barrel.type`](#type)                    | Named exports or a wildcard export.                             | Required when `output.barrel` is an object                      |
| ↳ [`output.barrel.nested`](#nested)                | Re-export subfolder barrels instead of leaf files. Plugin only. | `false`                                                         |
| ↳ [`output.barrel.namespace`](#namespace)          | Add a named namespace per subfolder. Plugin only.               | `false`                                                         |

### Option details

#### output.barrel

Kubb writes an `index.ts` in every folder of a plugin's output, and a root barrel when `output.barrel` is set on `defineConfig`. For two plugins that write to `models` and `clients`:

```tree
src/gen/
├── index.ts              root barrel
├── models
│   ├── index.ts          plugin barrel
│   ├── Pet.ts
│   └── User.ts
└── clients
    ├── index.ts          plugin barrel
    ├── pet
    │   ├── index.ts
    │   └── getPetById.ts
    └── store
        ├── index.ts
        └── getInventory.ts
```

|          |                                                                              |
| -------- | ---------------------------------------------------------------------------- |
| Type     | `{ type: 'all' \| 'named', nested?: boolean, namespace?: boolean } \| false` |
| Required | `false`                                                                      |
| Default  | `false`                                                                      |

- The root `output.barrel` accepts only `type` and is always flat.
- A plugin without its own `output.barrel` uses the root `type`.
- `false` on a plugin writes no barrel for it and leaves its files out of the root barrel.

> [!WARNING]
> Passing your own `output` to a plugin, as in `pluginTs({ output: { path: 'types' } })`, replaces its default `{ type: 'named' }`. With the root `output.barrel` at `false`, that plugin then gets no barrels.

See [Barrel rules](#which-barrel-setting-applies).

#### type

Export style of the barrel files.

|          |                                          |
| -------- | ---------------------------------------- |
| Type     | `'all' \| 'named'`                       |
| Required | `true` when `output.barrel` is an object |

Value `'named'`:

Re-exports each symbol by name, with values and types in separate statements, which suits tree-shaking and explicit imports.

Value `'all'`:

Writes `export *` per file, a smaller barrel.

For a plugin output with `post.ts`, `types/User.ts`, and `user.ts`:

```typescript ['named']
// src/gen/api/index.ts
export { getPost } from './post'
export type { Post } from './post'
export type { User } from './types/User'
export { getUser } from './user'
```

```typescript ['all']
// src/gen/api/index.ts
export * from './post'
export * from './types/User'
export * from './user'
```

#### nested

Changes what each barrel references. Kubb writes a barrel in every folder either way. Works on a plugin's `output.barrel` only.

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `false`   |

| Value             | The plugin's top barrel re-exports                 | Import from    |
| ----------------- | -------------------------------------------------- | -------------- |
| `false` (default) | Every leaf file below it                           | The top folder |
| `true`            | Its own files and the `index.ts` of each subfolder | Any depth      |

```typescript [nested: false]
// src/gen/api/index.ts
export * from './post'
export * from './types/User'
export * from './user'

// src/gen/api/types/index.ts
export * from './User'
```

```typescript [nested: true]
// src/gen/api/index.ts
export * from './post'
export * from './types/index'
export * from './user'

// src/gen/api/types/index.ts
export * from './User'
```

#### namespace

Exposes each immediate subfolder as a named namespace, such as `PetService`, next to its standalone exports.

|          |           |
| -------- | --------- |
| Type     | `boolean` |
| Required | `false`   |
| Default  | `false`   |

- Works on a plugin's `output.barrel` only, and turns on nested barrels even when `nested` is unset or `false`.
- Needs the plugin's own `output.path`. A plugin that writes to the output root gets a `KUBB_PLUGIN_WARNING` and no namespaces.
- A namespace takes the PascalCase folder name. Name the folders with `group.name`.

For tag-grouped fetch clients, leave the fetch `sdk` option unset so React Query can import the standalone operation functions:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginReactQuery } from '@kubb/plugin-react-query'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', barrel: { type: 'named' } },
  adapter: adapterOas({ integerType: 'number' }),
  plugins: [
    pluginTs({ output: { path: 'types' } }),
    pluginFetch({
      output: { path: 'client', barrel: { type: 'named', namespace: true } },
      group: { type: 'tag', name: ({ group }) => `${group}Service` },
    }),
    pluginReactQuery({ output: { path: 'hooks' }, hooks: true }),
  ],
})
```

```typescript [src/gen/client/index.ts]
export * from './petService/index'
export * as PetService from './petService/index'
```

```typescript [src/example.ts]
import { PetService, getPetById } from './gen/client'

await PetService.getPetById({ path: { petId: 123 } })
await getPetById({ path: { petId: 123 } })
```

For a `pet` tag, the operations land in `src/gen/client/petService/`. Both calling styles work next to the generated hooks and query options. The example sets [`integerType: 'number'`](../adapters/adapter-oas.md#integertype) to pass `123` as an `int64` id.

See [Namespaces for tag groups](#namespaces-for-tag-groups).

## Notes

- Migration (5.11 → 5.20): `output.barrel.namespace` was added in 5.15.0 (changelog v5.15.0)
- Migration (5.20 → 5.40): a new guide `guides/barrel-rules` documents which setting applies per plugin (table above). The 5.40.0 docs no longer state that namespace names starting with a digit get an `_` prefix; they say a name that does not start with a letter gets one. Export-name collisions: the 5.40.0 docs no longer describe the diagnostic or the `named`-keeps-first behavior (5.20.0 reported a diagnostic on a name collision, and a `named` barrel kept the first one)
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: Default changes in v5: the root barrel default is `false` (`'named'` in v4). `output.barrelType` was replaced by `barrel: { type, nested }` (`'named'` → `{ type: 'named' }`, `'all'` → `{ type: 'all' }`, a plugin's `'propagate'` → `{ type: 'named', nested: true }`, `false` → `false`)
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: Passing a plugin its own `output` object replaces that plugin's default `barrel: { type: 'named' }` and falls back to the root setting (for example `pluginTs({ output: { path: 'types' } })` uses `config.output.barrel`)
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: A plugin's `output.barrel: false` disables that barrel and also excludes its files from the root barrel
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: A plugin with `output.mode: 'file'` has no barrel of its own, and the root barrel re-exports its file directly
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: The barrel plugin runs after all other plugins, so each barrel sees the final set of files. It is resolved per plugin from `output.barrel`, then the root `output.barrel`, and finally `false`. `defineConfig` adds `pluginBarrel()` to `plugins` if it is missing
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: Cases where no barrel is attached: `output.mode: 'file'` (the root barrel re-exports the file directly), and a plugin without its own `output.path` that writes to the output root (the root barrel picks up the file). When a plugin's `output.path` resolves outside the root `output.path`, a directory barrel fails the build with `KUBB_PATH_TRAVERSAL`, while `barrel: false` and `mode: 'file'` are not checked
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: Barrel contents: the `.ts` / `.tsx` / `.js` / `.jsx` files under the folder are re-exported in name order (other `index.ts` files are not re-exported as leaves). The barrel file name is always `index.ts`. With `type: 'named'`, a file without sources is re-exported as a whole, and with `type: 'all'`, a file whose sources are all non-indexable is excluded. With `nested`, the barrels of subfolders are always joined with `export *`, even with `type: 'named'`. A plugin's barrel receives the plugin's own `output.banner` / `output.footer` only when the plugin sets them, the default "Generated by Kubb" note is not added, and the root barrel receives neither
- Carried over from the previous revision of this page (kubb 5.40.0), not re-checked against the current docs: When the config defines `shared`, the barrel also re-exports the shared schemas, and the shared directory itself gets no barrel
- Source: https://kubb.dev/extensions/kubb-labs/plugin-barrel/overview (`packages/plugin-barrel/docs/overview.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-barrel/options (`packages/plugin-barrel/docs/options.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-barrel/guides/barrel-rules (`packages/plugin-barrel/docs/guides/barrel-rules.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-axios](./plugin-axios.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [migration-guide](../guides/migration-guide.md)
