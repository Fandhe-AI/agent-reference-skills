# Barrel files

## Signature / Usage

A barrel is an `index.ts` that re-exports a folder. `defineConfig` registers [`@kubb/plugin-barrel`](../plugins/plugin-barrel.md), which writes no root barrel and a `{ type: 'named' }` barrel in each plugin folder by default. This config turns on the root barrel, writes `export *` barrels in every TypeScript subfolder, and leaves the Zod files out:

```typescript [kubb.config.ts]
output: { path: './src/gen', barrel: { type: 'named' } },
plugins: [
  pluginTs({ output: { path: 'types', barrel: { type: 'all', nested: true } } }),
  pluginZod({ output: { path: 'zod', barrel: false } }),
],
```

> [!IMPORTANT]
> Your own `output` on a plugin replaces its default, barrel included, so set `barrel` in it or the plugin falls back to the root `output.barrel`. A plugin writes a barrel only when its `output.path` has no file extension.

[`output.barrel`](../reference/plugin-options.md#outputbarrel) has each export style and the `nested` and `namespace` fields.

## Notes

- Migration (5.20 → 5.40): the plugin-barrel overview adds `namespace` (plugin only; turns on nested barrels and adds a named namespace per subfolder, such as `PetService`) next to `type` and `nested`, and `shared: { path }` (v5.22.0, #4352) makes barrels re-export the shared schemas a config defines, with no barrel in the shared directory. `pluginBarrel()` takes no arguments and reads the plugin's resolver from the running `kubb:plugins:end` hook (v5.23.2, #4711). A barrel written outside the output root fails with `KUBB_PATH_TRAVERSAL` and types go in a separate `export type` statement (v5.20.2, #4634).
- Migration (5.11 → 5.20): the root `output.barrel` is no longer described as "the default every plugin inherits"; a plugin inherits it only when its own `output` sets no `barrel` (docs diff 5.11 → 5.20, see also `reference/configuration`)
- Source: https://kubb.dev/docs/5.x/how-to/recipes#barrel-files (`docs/5.x/how-to/recipes.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [creating-plugins.md](./creating-plugins.md)
