# Kit: Plugins

A plugin generates code from the AST. Define one with `defineExtension` and `kind: 'plugin'`. Its `setup` registers templates, a resolver, and macros, then returns the options templates read as `ctx.options`.

## Signature / Usage

```typescript
import { defineExtension, type PluginType } from 'kubb/kit'

type PluginExample = PluginType<'plugin-example', { prefix?: string }, { prefix: string }>

export const pluginExample = defineExtension<PluginExample>({
  kind: 'plugin',
  meta: { name: 'plugin-example', version: '1.0.0' },
  dependencies: { 'plugin-ts': {} },
  setup(options, kubb) {
    // Register resolvers, templates, and macros on `kubb`.
    return { prefix: options.prefix ?? '' }
  },
})
```

`PluginType<TName, TOptions, TResolvedOptions, TResolver, TPrinter>` from `kubb/kit` types the plugin. `TOptions` is what users pass, and `TResolvedOptions` is what `setup` returns. `TResolver` types `ctx.resolver` and defaults to `Resolver`. `TPrinter` types `ctx.printer`. Core's `PluginType` from `@kubb/core` takes only the first three.

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `setup` | `(options, kubb: KitSetupContext) => TResolvedOptions` | Runs once per build, before `kubb:plugin:setup`. Can be `async`. |
| `dependencies` | `ExtensionDependencies` | Plugins this one builds on. |
| `enforce` | `'pre' \| 'post'` | Runs the plugin before or after the others. Dependencies still run first. |
| `hooks` | `{ [hook]: handler }` | Handlers for any lifecycle hook. |

`kind` and `meta` are required, as for every extension.

### Setup context

`setup` and the `kubb:plugin:setup` hook register resolvers, templates, macros, and printers with the `kubb/kit` composables `setResolver`, `addTemplate`, `addMacro`, `setPrinter`, and `provide`. Composables take no context argument, so helpers that `setup` calls can use them too. `setMacros` is deprecated: it replaces the macros registered so far, where `addMacro` adds to them. Pass the user's `macros` option to `addMacro(...macros)` instead.

```typescript
import { addTemplate, createResolver, defineExtension, defineTemplate, requirePlugin, setResolver } from 'kubb/kit'

const resolver = createResolver({ pluginName: 'plugin-example' })
const template = defineTemplate({ kind: 'Operation', render: () => [] })

export const pluginExample = defineExtension({
  kind: 'plugin',
  meta: { name: 'plugin-example' },
  setup(options) {
    requirePlugin('plugin-ts')
    setResolver(resolver)
    addTemplate(template)
    return options
  },
})
```

The setup context, typed `KitSetupContext`, has the same composables as methods. `kubb.setResolver(...)` registers the same as `setResolver(...)`:

```typescript
export const pluginExample = defineExtension({
  kind: 'plugin',
  meta: { name: 'plugin-example' },
  setup(options, kubb) {
    kubb.setResolver(resolver)
    kubb.addTemplate(template)
    return options
  },
})
```

The composables and the methods work only in a plugin defined with `defineExtension` from `kubb/kit`. The setup context is the `kubb` argument of `setup` and the `ctx` argument of `kubb:plugin:setup`:

| Member | Signature | Purpose |
| --- | --- | --- |
| `setOptions` | `(options: ResolvedOptions) => void` | Sets the resolved options. In `setup`, return them instead. |
| `injectFile` | `(file: UserFileNode) => void` | Adds a file outside generation. Set `copy` to an absolute path to copy a template. |
| `requirePlugin` | `(name: string) => Plugin` | Returns another plugin, or fails with `KUBB_PLUGIN_NOT_FOUND`. |
| `memo` | `(key: string, compute: () => T) => T` | Computes a value once per build, shared by every plugin. `memo.get(key)`, `memo.set(key, value)` and `memo.has(key)` read and replace a value directly. |
| `plugin` | `{ name: string, meta: ExtensionMeta }` | The name and meta of the plugin being set up. |
| `config` | `Config` | The resolved build configuration. Composable: `useConfig()`. |
| `options` | `TOptions` | The options the user passed. Composable: `useOptions()`. |
| `addTemplate`, `setResolver`, `addMacro`, `setMacros`, `setPrinter`, `provide` | Same as the composables | Kit's setup composables, as methods. |

Each method has a composable of the same name, such as `requirePlugin()`. The setup context is also `this`, so in `setup` and `kubb:plugin:setup`, `this`, `ctx`, and `useKubb()` are the same object. `tryUseKubb()` returns `undefined` outside a plugin hook instead of throwing. `withContext` runs other code with a context (see Context).

`setOptions()`, `useOptions()`, and `injectFile()` work only in `setup` and `kubb:plugin:setup`, and throw `KUBB_NO_CONTEXT` anywhere else.

### Printer

`setPrinter(factory)` registers the printer templates use. Kit calls the factory with the printer context as its argument, `this`, and `useKubb()`: once per build, and once more for each `override` that matches a node. Templates get the result as `ctx.printer` and pass per-node options with `printer.with(...)`. Type an exported factory with `PrinterFactory<PluginType>` so its `ctx`, a `PrinterContext`, is inferred.

```typescript
import { addTemplate, createPrinter, defineExtension, defineTemplate, type PluginType, type Resolver, setPrinter } from 'kubb/kit'

const printerExample = createPrinter((options: { name?: string }) => ({ name: 'example', options, nodes: { string: () => 'string' } }))

type PluginExample = PluginType<'plugin-example', object, object, Resolver, ReturnType<typeof printerExample>>

const template = defineTemplate<PluginExample>({
  kind: 'Schema',
  render(node, ctx) {
    ctx.info(`${node.name}: ${ctx.printer.with({ name: node.name }).print(node)}`)
    return null
  },
})

export const pluginExample = defineExtension<PluginExample>({
  kind: 'plugin',
  meta: { name: 'plugin-example' },
  setup(options) {
    setPrinter<PluginExample>(() => printerExample())
    addTemplate(template)
    return options
  },
})
```

### Shared option types

`PluginOptions` and `ResolvedPluginOptions` type the options every plugin shares: `output`, `group`, `include`, `exclude`, and `override`. Intersect them with the plugin's own keys. The type argument is the options object an `override` entry can set.

```typescript
import type { PluginOptions, PluginType, ResolvedPluginOptions } from 'kubb/kit'

export type Options = PluginOptions<ResolvedOptions> & {
  prefix?: string
}

export type ResolvedOptions = ResolvedPluginOptions<ResolvedOptions> & {
  prefix: string
}

export type PluginExample = PluginType<'plugin-example', Options, ResolvedOptions>
```

| Type | Keys |
| --- | --- |
| `PluginOptions` | What users pass: optional `output`, `group`, `exclude`, `include`, and `override`. |
| `ResolvedPluginOptions` | What `setup` returns: `output`, `exclude`, `include` or `undefined`, `override`, `group` or `null`. |

### Plugin naming

| Surface | Pattern | Example |
| --- | --- | --- |
| npm package | `@<scope>/plugin-<name>` or `kubb-plugin-<name>` | `@kubb/plugin-zod` |
| `meta.name` | `plugin-<name>` | `'plugin-zod'` |
| Factory export | `plugin<Name>` | `pluginZod` |
| Name constant | `plugin<Name>Name` | `pluginZodName` |
| `PluginType` alias | `Plugin<Name>` | `PluginZod` |

Type the name constant with `satisfies`: `export const pluginZodName = 'plugin-zod' satisfies PluginZod['name']`.

### Provide

`provide(name, factory, { priority })` offers a resolver under a shared name, such as `'types'`. A template reads it with `from(name)` (see Templates), without naming the plugin behind it.

- The provider with the highest `priority` wins. On a tie, the first one stays. `priority` defaults to `0`.
- Kit calls `factory` once, the first time a template asks for the name, so `factory` can call `getResolver`.
- A name that a plugin in the config already uses fails with `KUBB_PLUGIN_FAILED`, since it would replace that plugin's resolver.
- `getResolver(name)` returns the provider's resolver as it is, for code that needs plain names without imports.

```typescript
import { defineExtension, getResolver, provide, type PluginType } from 'kubb/kit'

type PluginTypes = PluginType<'plugin-types', object, object, ResolverTypes>

export const pluginTypes = defineExtension<PluginTypes>({
  kind: 'plugin',
  meta: { name: 'plugin-types' },
  setup(options) {
    provide('types', () => getResolver('plugin-types'))
    return options
  },
})
```

Add the plugin to `Kubb.PluginRegistry` and each provided name to `Kubb.ProvideRegistry`, so `getResolver` and `from(name)` are typed:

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

### Memo caches

`memo` caches a value a plugin computes many times.

| Call | Cache |
| --- | --- |
| `this.memo(key, compute)` in a resolver | Computes each value once per build. |
| `memo(store, key, compute)` | Caches in a store the caller owns, outside a build: a `Map`, a `WeakMap`, or `memo.create()`. |

- `memo.create({ weak: true })` frees an entry with its key.
- `memo.create({ max })` empties the store when it is full.
- To type a `this.memo` value, register the key's `prefix:` and its value type in `Kubb.MemoRegistry`.

```typescript
import { memo } from 'kubb/kit'

const patterns = memo.create<string, RegExp>({ max: 1000 })

export const toRegExp = (pattern: string) => memo(patterns, pattern, () => new RegExp(pattern))
```

### Setup composables

When `setup` awaits something before it calls a composable, the composable still reads the context of the plugin being set up.

## Notes

- Source: https://kubb.dev/docs/5.x/reference/kit/plugins (docs/5.x/reference/kit/plugins.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `addGenerator` and `defineGenerator` are deprecated in favor of `defineTemplate` and `addTemplate` (v5.23.5, #4741; removed in Kubb v6 per `reference/deprecations.md`). `setMacros` is deprecated and `addMacro(...macros)` takes several macros (v5.23.5, #4742). `setPrinter` was added in v5.23.2 (#4701), `provide` / `from` / `code` in v5.23.2 (#4719), and `PluginOptions` / `ResolvedPluginOptions` are exported from v5.23.0 (#4679). The `kubb` argument of `setup` is documented as `KitSetupContext` (the `@kubb/kit` type definitions extend core's `KubbPluginSetupContext` with the kit composables as methods); the 5.20 docs named `KubbPluginSetupContext`. The kit type definitions still list the deprecated `addGenerator` method on that context.
- `definePlugin` is deprecated. Use `defineExtension` with `kind: 'plugin'`: rename the call and add `kind: 'plugin'`.
- The `Plugin` the factory returns keeps the user's raw options in `plugin.options` and takes its `name` from `meta.name`.
- Plugin names follow `plugin-<feature>`, such as `plugin-react-query` or `plugin-zod`.
- Import only `compatibility` from `kubb-extension.json` into `meta` so Kubb checks the same ranges at runtime.

## Related

- [Extensions](./extensions.md)
- [Templates](./templates.md)
- [Generators](./generators.md)
- [Resolvers](./resolvers.md)
- [Context](./context.md)
- [Lifecycle hooks](./hooks.md)
- [Manifest](./manifest.md)
