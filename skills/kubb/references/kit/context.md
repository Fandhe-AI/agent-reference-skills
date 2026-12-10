# Kit: Context

Kubb runs every plugin hook with one context object. In each hook, `this`, the `ctx` argument, and `useKubb()` are that object, also after an `await`. Composables read it, so they work in every hook, not only in `setup`.

## Signature / Usage

```typescript
import { defineExtension, getResolver, memo, useConfig } from 'kubb/kit'

export const pluginExample = defineExtension({
  kind: 'plugin',
  meta: { name: 'plugin-example' },
  hooks: {
    'kubb:plugin:visit:schema'(node) {
      const names = memo('plugin-example:names', () => new Set<string>())
      if (node.name) names.add(getResolver('plugin-ts').name(node.name))
      console.log(useConfig().root, this.plugin.name)
    },
  },
})
```

### Where code runs

The context depends on where code runs. Printer handlers and macro callbacks get their own context as `this` and as their second argument, while `useKubb()` returns the context of the hook that runs them.

| Code | `this` and `ctx` | `useKubb()` returns |
| --- | --- | --- |
| `setup` and `kubb:plugin:setup` | The setup context | The setup context |
| Events Kubb fires: `kubb:build:start`, `kubb:plugin:start`, `kubb:plugin:end`, `kubb:plugins:end`, `kubb:build:end` | The plugin's own visit context | The plugin's own visit context |
| Events fired inside a hook, with `ctx.hooks.callHook(...)` | The context of the hook that fired the event | The context of the hook that fired it |
| Visit hooks: `kubb:plugin:visit:start`, `:schema`, `:operation`, `:end` | The plugin's visit context | The plugin's visit context |
| Template `render` and the `kubb:generate:*` events | The template context | The template context |
| The printer factory | The printer context | The printer context |
| Printer handlers | The printer context, with `transform` and `base` | The template context |
| Macro callbacks | The walk context, with the node's `parent` | The visit context of the running hook |

A plugin has one visit context per build. Its bus hooks and its visit hooks get the same object, so a value set on it in `kubb:build:start` is there in `kubb:plugin:visit:schema`.

- The setup context holds `options`, `setOptions`, `injectFile` and the members every context has.
- The visit context holds `config`, `plugin`, `memo`, `hooks`, `requirePlugin`, `upsertFile` and the other visit hook members.
- The template context is the visit context plus `resolver`, `getResolver(name)`, per-node `options`, `printer`, `file`, and `from`.

### Composables

Use composables for plugin-level concepts in `setup`, and read `ctx` for the rest.

| Composable | Works in |
| --- | --- |
| `useKubb()`, `tryUseKubb()` | Any hook. `tryUseKubb()` returns `undefined` outside one instead of throwing. |
| `useConfig()`, `requirePlugin(name)` | Any hook. |
| `memo(key, fn)`, `memo.get`, `memo.set`, `memo.has` | Any hook. They read the build memo of the running hook. |
| `memo(store, key, fn)` | Anywhere. It caches in the store passed to it and needs no hook. |
| `getResolver(name)` | Any hook. Pass a memo as the second argument, `getResolver(name, memo)`, outside a hook. |
| `setOptions()`, `useOptions()`, `injectFile()` | `setup` and `kubb:plugin:setup`. Elsewhere they throw `KUBB_NO_CONTEXT`. |
| `addTemplate()`, `setResolver()`, `addMacro()`, `setMacros()`, `setPrinter()`, `provide()` | `setup` and `kubb:plugin:setup` of a plugin defined with `defineExtension` from `kubb/kit`. |

Outside every hook, a composable that needs a context throws `KUBB_NO_CONTEXT`. In a plugin defined with `defineExtension` from `kubb/kit`, the setup context also has the setup composables as methods (see Plugins).

## `withContext`

`withContext(ctx, fn)` runs `fn` with `ctx` as its `this`, its argument and the value `useKubb()` returns, also after an `await` in `fn`. It returns what `fn` returns. Kubb runs every hook through it.

```typescript
function withContext<TContext extends object, TResult>(ctx: TContext, fn: (this: TContext, ctx: TContext) => TResult): TResult
```

It runs custom callbacks with a context, so composables work there too:

```typescript
import { useKubb, withContext } from 'kubb/kit'

await withContext(ctx, async function () {
  console.log(this === useKubb()) // true
})
```

### In tests

A plugin test can call a template or hook through `withContext` instead of `kubbContext.run`. It also sets `this`, so code that reads `this` or `useKubb()` sees the test context:

```typescript
import { withContext } from 'kubb/kit'

const files = await withContext(ctx, (ctx) => typeSchema.render.call(ctx, node, ctx))
```

## Notes

- Source: https://kubb.dev/docs/5.x/reference/kit/context (docs/5.x/reference/kit/context.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): this page is new in the 5.40 docs. `withContext(ctx, fn)` was added in v5.23.2 (#4705, #4706, #4707); generators and the printer factory run with the generator context so `this`, `ctx` and `useKubb()` are the same object (#4709); `memo.get` / `memo.set` / `memo.has` (#4696) and the plugin visit hooks `kubb:plugin:visit:start` / `:schema` / `:operation` / `:end` (#4697) were added in the same release.
- The earlier docs said composables throw `KUBB_NO_CONTEXT` outside `setup` and `kubb:plugin:setup`; per 5.40, only the setup-only composables do, and `useKubb()`, `useConfig()`, `memo()` and `getResolver()` work in every hook.

## Related

- [Plugins](./plugins.md)
- [Templates](./templates.md)
- [Lifecycle hooks](./hooks.md)
- [AST](./ast.md)
