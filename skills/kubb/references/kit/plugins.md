# Kit: Plugins

## Signature / Usage

A plugin generates code from the AST. Define one with [`defineExtension`](./extensions.md#defineextension) and `kind: 'plugin'`: `setup` registers [templates](./templates.md), a [resolver](./resolvers.md), and macros, and returns the options templates read as `ctx.options`. [Create a Kubb plugin](../guides/creating-plugins.md) builds one step by step.

### Less common cases

#### Provide

`provide(name, factory, { priority })` offers a resolver under a shared name, which a template reads with [`from(name)`](./templates.md#from-and-code) without naming its plugin: `provide('types', () => getResolver('plugin-types'))`.

- The provider with the highest `priority`, `0` by default, wins. On a tie, the first stays.
- Kit calls `factory` once, on first use, so it can call `getResolver`.
- A name a plugin in the config already uses fails with `KUBB_PLUGIN_FAILED`.
- `getResolver(name)` returns the provider's resolver unchanged, for plain names without imports.

To type `getResolver` and `from(name)`, add the plugin to `Kubb.PluginRegistry` and each provided name to `Kubb.ProvideRegistry`:

```typescript
declare global {
  namespace Kubb {
    interface PluginRegistry {
      'plugin-types': PluginTypes
    }
    interface ProvideRegistry {
      types: ResolverTypes
    }
  }
}
```

#### Memo caches

`this.memo(key, compute)` in a resolver computes each value once per build. To type its value, register the key's `prefix:` and value type in `Kubb.MemoRegistry`. Outside a build, `memo(store, key, compute)` caches in a store the caller owns: a `Map`, a `WeakMap`, or `memo.create()`, which frees an entry with its key under `{ weak: true }` and empties when full under `{ max }`.

```typescript [patterns.ts]
import { memo } from 'kubb/kit'

const patterns = memo.create<string, RegExp>({ max: 1000 })
export const toRegExp = (pattern: string) => memo(patterns, pattern, () => new RegExp(pattern))
```

## Options / Props

### Plugin definition

Besides [`meta`](./extensions.md#meta) and the [factory statics](./extensions.md#factory-statics), a plugin takes these fields:

| Field          | Type                                                                       | Required | Description                                                           |
| -------------- | -------------------------------------------------------------------------- | -------- | --------------------------------------------------------------------- |
| `setup`        | `(options, kubb: KitSetupContext) => TResolvedOptions`                     | No       | Runs once per build, before `kubb:plugin:setup`. Can be `async`.      |
| `dependencies` | [`ExtensionDependencies`](./extensions.md#dependencies) | No       | Plugins this one builds on.                                           |
| `enforce`      | `'pre' \| 'post'`                                                          | No       | Runs the plugin before or after others. Dependencies still run first. |
| `hooks`        | `{ [hook]: handler }`                                                      | No       | Handlers for any [lifecycle hook](./hooks.md).     |

```typescript [plugin-example.ts]
import { addTemplate, createResolver, defineExtension, defineTemplate, type PluginType, setResolver } from 'kubb/kit'

type PluginExample = PluginType<'plugin-example', { prefix?: string }, { prefix: string }>
const resolver = createResolver({ pluginName: 'plugin-example' })
const template = defineTemplate({ kind: 'Operation', render: () => [] })

export const pluginExample = defineExtension<PluginExample>({
  kind: 'plugin',
  meta: { name: 'plugin-example', version: '1.0.0' },
  setup(options) {
    setResolver(resolver)
    addTemplate(template)
    return { prefix: options.prefix ?? '' }
  },
})
```

`PluginType<TName, TOptions, TResolvedOptions, TResolver, TPrinter>` from `kubb/kit` types the plugin: what users pass, what `setup` returns, `ctx.resolver` (default `Resolver`), and `ctx.printer`. Core's `PluginType` takes only the first three.

### Setup context

`KitSetupContext` is the `kubb` argument of `setup`, the `ctx` of `kubb:plugin:setup`, `this` in both, and `useKubb()` there. Each member is also a composable from `kubb/kit`, so helpers that `setup` calls can use them, also after an `await`.

| Member                        | Signature                                 | Purpose                                                                                                    |
| ----------------------------- | ----------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `addTemplate`                 | `(template, { renderer? }?) => void`      | Registers a [template](./templates.md).                                                 |
| `setResolver`                 | `(resolver: ResolverInput) => void`       | Registers the plugin's [resolver](./resolvers.md), a patch, or a list of them.          |
| `addMacro`                    | `(...macros: Array<Macro>) => void`       | Adds [macros](./ast.md#astmacro), such as the user's `macros` option.                     |
| `setMacros`                   | `(macros: ReadonlyArray<Macro>) => void`  | Deprecated. Replaces the macros registered so far.                                                         |
| `setPrinter`                  | `(factory) => void`                       | Registers the [printer](#printer).                                                                         |
| `provide`                     | `(name, factory, { priority? }?) => void` | Offers a resolver under a [shared name](#provide).                                                         |
| `setOptions`                  | `(options: ResolvedOptions) => void`      | Sets the resolved options. In `setup`, return them.                                                        |
| `injectFile`                  | `(file: UserFileNode) => void`            | Adds a file outside generation, or copies a template from an absolute `copy` path.                         |
| `requirePlugin`               | `(name: string) => Plugin`                | Returns a plugin, or fails with `KUBB_PLUGIN_NOT_FOUND`.                                                   |
| `memo`                        | `(key: string, compute: () => T) => T`    | Computes a value once per build, shared across plugins. `memo.get`, `.set`, and `.has` access it directly. |
| `plugin`, `config`, `options` | `{ name, meta }`, `Config`, `TOptions`    | The plugin being set up, the resolved config (`useConfig()`), and the user's options (`useOptions()`).     |

> [!WARNING]
> `addTemplate`, `setResolver`, `addMacro`, `setMacros`, `setPrinter`, and `provide` work only in a plugin defined with `defineExtension` from `kubb/kit`. `setOptions()`, `useOptions()`, and `injectFile()` work only in `setup` and `kubb:plugin:setup`, and throw [`KUBB_NO_CONTEXT`](../reference/diagnostics.md#kubb_no_context) anywhere else. [Composables](./context.md#composables) lists where the others work.

#### Printer

`setPrinter(factory)` registers the printer templates get as `ctx.printer`. Kit calls the factory with the printer context as argument, `this`, and `useKubb()`, once per build and once per matching `override`. Type an exported factory with `PrinterFactory<PluginType>` to infer its `PrinterContext`.

```typescript [plugin-example.ts]
import { createPrinter, setPrinter } from 'kubb/kit'

const printerExample = createPrinter((options: { name?: string }) => ({ name: 'example', options, nodes: { string: () => 'string' } }))

setPrinter<PluginExample>(() => printerExample())
// per-node options in a template: ctx.printer.with({ name: node.name }).print(node)
```

### Shared option types

`PluginOptions` (what users pass, all optional) and `ResolvedPluginOptions` (what `setup` returns, with `include` and `exclude` possibly `undefined` and `group` possibly `null`) type the [options every plugin shares](../reference/plugin-options.md): `output`, `group`, `include`, `exclude`, and `override`. Intersect them with the plugin's keys. The type argument is what an `override` entry can set.

```typescript [types.ts]
import type { PluginOptions, ResolvedPluginOptions } from 'kubb/kit'

export type Options = PluginOptions<ResolvedOptions> & { prefix?: string }
export type ResolvedOptions = ResolvedPluginOptions<ResolvedOptions> & { prefix: string }
```

### Plugin naming

| Surface            | Pattern                                          | Example            |
| ------------------ | ------------------------------------------------ | ------------------ |
| npm package        | `@<scope>/plugin-<name>` or `kubb-plugin-<name>` | `@kubb/plugin-zod` |
| `meta.name`        | `plugin-<name>`                                  | `'plugin-zod'`     |
| Factory            | `plugin<Name>`                                   | `pluginZod`        |
| Name constant      | `plugin<Name>Name`                               | `pluginZodName`    |
| `PluginType` alias | `Plugin<Name>`                                   | `PluginZod`        |

Type the constant with `satisfies`: `export const pluginZodName = 'plugin-zod' satisfies PluginZod['name']`.

## Notes

- `definePlugin` is deprecated and removed in Kubb v6 (see [deprecations](../reference/deprecations.md)). Use `defineExtension` with `kind: 'plugin'`.
- Migration (5.20 → 5.40): `addGenerator` and `defineGenerator` are deprecated in favor of `defineTemplate` and `addTemplate` (v5.23.5, #4741; removed in Kubb v6 per `reference/deprecations.md`). `setMacros` is deprecated and `addMacro(...macros)` takes several macros (v5.23.5, #4742). `setPrinter` was added in v5.23.2 (#4701), `provide` / `from` / `code` in v5.23.2 (#4719), and `PluginOptions` / `ResolvedPluginOptions` are exported from v5.23.0 (#4679). The `kubb` argument of `setup` is documented as `KitSetupContext` (the `@kubb/kit` type definitions extend core's `KubbPluginSetupContext` with the kit composables as methods); the 5.20 docs named `KubbPluginSetupContext`. The kit type definitions still list the deprecated `addGenerator` method on that context.
- Source: https://kubb.dev/docs/5.x/reference/kit/plugins (`docs/5.x/reference/kit/plugins.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Extensions](./extensions.md)
- [Templates](./templates.md)
- [Generators](./generators.md)
- [Resolvers](./resolvers.md)
- [Context](./context.md)
- [Lifecycle hooks](./hooks.md)
- [Manifest](./manifest.md)
