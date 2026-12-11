# Barrel files

Barrel file は、ディレクトリ内のすべてを re-export する `index.ts`。利用側は 1 か所から import できる。`@kubb/plugin-barrel` は `kubb` に同梱され、`defineConfig` が自動登録する。root barrel は既定で無効のため、`output.barrel` を設定するまで Kubb は root の `index.ts` を書かない。各 Plugin の既定 `output` は `barrel: { type: 'named' }` を持つため、`pluginTs()` のような Plugin は既に `types/index.ts` を書く。

## ルート barrel を有効化する

`defineConfig` の `output.barrel` を設定すると root の `index.ts` が書かれる。Plugin は自身の `output` に `barrel` が無いときのみこの値を継承する。既定の `output` のままの Plugin は `{ type: 'named' }` を保つ。`type` は per-symbol の re-export なら `'named'`、`export *` なら `'all'`。

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', barrel: { type: 'named' } },
  plugins: [pluginTs()],
})
```

## Plugin 単位で調整する

Setting `barrel` inside a plugin's `output` changes or disables that plugin's barrel. `nested: true` writes an `index.ts` into each subdirectory instead of one flat barrel. `false` generates no barrel for that plugin and also excludes its files from the root barrel. `namespace` enables nested barrels and adds a named namespace per subfolder (such as `PetService`) (plugins only).

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', barrel: { type: 'named' } },
  plugins: [
    pluginTs({ output: { path: 'types', barrel: { type: 'all', nested: true } } }),
    pluginZod({ output: { path: 'zod', barrel: false } }),
  ],
})
```

## Notes

- Plugin が barrel を持つのは `output.mode: 'directory'` のときのみ（ファイル拡張子のない `output.path` が暗黙にこのモードを意味する）。
- `type` の違いの詳細は `@kubb/plugin-barrel` の options（`type`）を参照。
- Source: https://kubb.dev/docs/5.x/how-to/recipes#barrel-files (kubb@5.40.0 docs/5.x/how-to/recipes.md, retrieved 2026-12-10). The plugin-level settings are in https://kubb.dev/extensions/kubb-labs/plugin-barrel (packages/plugin-barrel/docs/{overview,options}.md and guides/barrel-rules.md of kubb@5.40.0)
- Removed upstream (5.40): the standalone `docs/5.x/how-to/barrel-files` page is gone; its content moved into the "Add barrel files" section of [recipes.md](./recipes.md) (`how-to/recipes#barrel-files`) and the `@kubb/plugin-barrel` docs. The 5.40 recipe keeps the defaults table (root barrel off; plugin folder `{ type: 'named' }` from the plugin's default `output`) and the example above, and states that your own `output` on a plugin replaces its default, barrel included, so set `barrel` in it or the plugin falls back to the root `output.barrel`.
- Migration (5.20 → 5.40): the plugin-barrel overview adds `namespace` (plugin only; turns on nested barrels and adds a named namespace per subfolder, such as `PetService`) next to `type` and `nested`, and `shared: { path }` (v5.22.0, #4352) makes barrels re-export the shared schemas a config defines, with no barrel in the shared directory. `pluginBarrel()` takes no arguments and reads the plugin's resolver from the running `kubb:plugins:end` hook (v5.23.2, #4711). A barrel written outside the output root fails with `KUBB_PATH_TRAVERSAL` and types go in a separate `export type` statement (v5.20.2, #4634).
- Migration (5.11 → 5.20): the root `output.barrel` is no longer described as "the default every plugin inherits"; a plugin inherits it only when its own `output` sets no `barrel` (docs diff 5.11 → 5.20, see also `reference/configuration`)

## Related

- [creating-plugins.md](./creating-plugins.md)
