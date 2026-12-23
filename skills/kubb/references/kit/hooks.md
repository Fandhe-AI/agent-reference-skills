# Kit: Lifecycle hooks

Each build phase fires a `kubb:*` hook on one shared emitter, typed by `KubbHooks`. Handlers can be async, and Kubb awaits each one.

## Signature / Usage

```ts
import { createKubb } from 'kubb'

const kubb = createKubb({
  input: './petStore.yaml',
  output: { path: './gen' },
})

kubb.hooks.hook('kubb:plugin:end', ({ plugin, duration }) => {
  console.log(`${plugin.name} finished in ${duration}ms`)
})

kubb.hooks.hook('kubb:build:end', ({ files }) => {
  console.log(`Generated ${files.length} files`)
})

await kubb.build()
```

Attach listeners before calling `build()`. `hook()` returns a function that removes the listener.

| Listener | Receives |
| --- | --- |
| A plugin's `hooks` map | The hooks from `kubb:setup:end` to `kubb:build:end`, including its own `kubb:plugin:setup`. Not the `lifecycle` and `generation` hooks, `kubb:setup:start`, or the output passes. See Hook listener scope below. |
| `kubb.hooks.hook(name, handler)` from `createKubb` | Every hook except `kubb:plugin:setup` and the visit hooks |

## Generation run

`.generate()` fires the `generation` and `setup` hooks. The CLI adds the `lifecycle` pair around all configs. A direct `.build()` or `.safeBuild()` fires none of them.

| Hook | Payload | Fires |
| --- | --- | --- |
| `kubb:lifecycle:start` | `{ version }` | When `kubb generate` starts, before the first config. CLI only. |
| `kubb:generation:start` | `{ config }` | When a run begins, before setup. |
| `kubb:setup:start` | none | Before the driver and storage are set up. |
| `kubb:setup:end` | none | After setup, before the build pipeline. Also fires when setup fails. |
| `kubb:generation:end` | `{ config, storage, status, diagnostics, filesCreated, hrStart }` | When the run finishes, after the output passes. |
| `kubb:generation:summary` | `{ duration, fileCount, failedPlugins, status }` | Right after `kubb:generation:end`, with the run's totals. `duration` is in milliseconds. |
| `kubb:lifecycle:end` | none | After the last config. CLI only. |

## Build pipeline

`.generate()`, `.build()`, and `.safeBuild()` all fire these hooks.

| Hook | Payload | Fires |
| --- | --- | --- |
| `kubb:plugin:setup` | `KubbPluginSetupContext` | Once per plugin, after its `setup` and before `kubb:build:start`. |
| `kubb:build:start` | `{ config, adapter, meta, nodeCounts, getPlugin, files, upsertFile }` | When the AST is ready, before plugins run. Skipped when no adapter parsed input. |
| `kubb:plugin:start` | `{ plugin }` | Before a plugin's templates run. |
| `kubb:generate:schema` | `(node, ctx)` | For each schema node the plugin keeps, after its `Schema` templates. |
| `kubb:generate:operation` | `(node, ctx)` | For each operation node the plugin keeps, after its `Operation` templates. |
| `kubb:generate:operations` | `(nodes, ctx)` | Once, with every kept operation node, after the `Operations` templates. |
| `kubb:plugin:end` | `{ plugin, duration, success, error, config, files, upsertFile }` | After a plugin finishes. |
| `kubb:plugins:end` | `{ config, files, upsertFile }` | After every plugin, before files reach the storage. Add aggregate files, such as a barrel, here. |
| `kubb:files:processing:start` | `{ files }` | Before the generated files are written. |
| `kubb:files:processing:update` | `{ files }` | As files are written. `files` holds progress records (`{ processed, total, percentage, file, config }`), not `FileNode`s. |
| `kubb:file:processed` | `{ file, source, stored }` | After each file is printed and handed to the storage. See File hook payloads below. |
| `kubb:files:processing:end` | `{ files, unchanged }` | After every file is written. `unchanged` lists the paths whose content did not change. |
| `kubb:build:end` | `{ files, config, outputDir }` | After every file is written and the adapter has settled. |

Kit fires the `kubb:generate:*` hooks, not core. They fire only for a plugin defined with `defineExtension` from `kubb/kit` that has templates of that kind, and only when an adapter parsed input.

## Output passes

These hooks fire after a build without errors, only from `.generate()` with `fsStorage`. Each group fires only when the config sets `output.format`, `output.lint`, or `output.postGenerate`.

| Hook | Payload | Fires |
| --- | --- | --- |
| `kubb:format:start` | none | Before the formatter runs. |
| `kubb:format:end` | none | After formatting. |
| `kubb:lint:start` | none | Before the linter runs. |
| `kubb:lint:end` | none | After linting. |
| `kubb:commands:start` | none | Before the `postGenerate` commands run. |
| `kubb:command:start` | `{ id, command, name, args }` | Before one `postGenerate` command runs. |
| `kubb:command:line` | `{ id, line }` | For each output line of a `postGenerate` command. |
| `kubb:command:end` | `{ id, command, name, args, success, error }` | After one `postGenerate` command finishes. A failed command also carries `stdout` and `stderr`. |
| `kubb:commands:end` | none | After every `postGenerate` command. Also fires when the run is aborted between them. |

## Messaging

These hooks carry log messages and diagnostics, and fire at any point.

| Hook | Payload | Fires for |
| --- | --- | --- |
| `kubb:info` | `{ message, info }` | An informational message. |
| `kubb:success` | `{ message, info }` | A step that completed. |
| `kubb:warn` | `{ message, info }` | A problem that does not fail the build. |
| `kubb:error` | `{ error, meta }` | An error without a diagnostic code, so its stack survives. |
| `kubb:diagnostic` | `{ diagnostic }` | A coded error, warning, or info, or an update notice. |

### Hook listener scope

A plugin's `hooks` map gets the hooks from `kubb:setup:end` to `kubb:build:end`.

- Kubb adds these listeners during setup and removes them when the build ends.
- Kubb calls the plugin's own `kubb:plugin:setup` handler directly, not through `kubb.hooks`.
- Each listener runs with a context as `this`, the same object `useKubb()` returns. The Context page lists the context of each hook.
- `.generate()` and the bundler plugins skip `kubb:lifecycle:start`.
- When a listener throws during the build, Kubb reports `KUBB_PLUGIN_FAILED` for its plugin. The other plugins still run, and their files are still written.

### Visit hooks

A plugin's `hooks` map can also hold four visit hooks. Kubb calls them for that plugin only, while it walks the input, and they never reach `kubb.hooks`.

| Hook | Payload | Fires |
| --- | --- | --- |
| `kubb:plugin:visit:start` | `(ctx)` | Once, before the first schema. |
| `kubb:plugin:visit:schema` | `(node, ctx)` | For each schema node, before the operations. |
| `kubb:plugin:visit:operation` | `(node, ctx)` | For each operation node. |
| `kubb:plugin:visit:end` | `(ctx)` | Once, after the last operation. |

- `ctx` is the template context without `resolver`, `getResolver`, per-node `options`, `printer`, `file`, and `from`. It is also `this` and `useKubb()`, the object the plugin's other hooks get, so composables such as `memo()` work.
- A plugin defined with `defineExtension` from `kubb/kit` runs its templates before its own visit hooks, with a resolver fixed when the walk starts.
- Each node reaches every plugin, in plugin order, before the walk moves on.
- When a visit hook throws, Kubb stops that plugin, reports `KUBB_PLUGIN_FAILED`, and runs the other plugins to the end. For the schema and operation hooks, the diagnostic names the failing node.

### File hook payloads

`kubb:file:processed` fires with `{ file, source, stored }` after each file is printed and handed to the storage.

| Field | Holds |
| --- | --- |
| `file` | The `FileNode`. |
| `source` | The printed text, before the storage trims it and before any output pass. |
| `stored` | What the storage held at that path, or `null` when the path was empty or `output.clean` emptied its folder. |

## Notes

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. Migration: the deprecated `kubb:hooks:*` and `kubb:hook:*` events are removed; listen to `kubb:commands:*` and `kubb:command:*`, which carry the same payloads (5.42.0, #5041).
- Source: https://kubb.dev/docs/5.x/reference/kit/hooks (kubb@5.40.0 docs/5.x/reference/kit/hooks.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): the plugin visit hooks `kubb:plugin:visit:start` / `:schema` / `:operation` / `:end` were added in v5.23.2 (#4697). The `postGenerate` hooks `kubb:hooks:start`, `kubb:hook:start`, `kubb:hook:line`, `kubb:hook:end`, `kubb:hooks:end` are renamed `kubb:commands:start`, `kubb:command:start`, `kubb:command:line`, `kubb:command:end`, `kubb:commands:end` (the old names were removed in 5.42.0; `runHook` becomes `runCommand`, v5.29.0, #4837). The `kubb:generate:*` hooks fire after the plugin's `Schema` / `Operation` / `Operations` templates. A plugin that throws now fails only itself with `KUBB_PLUGIN_FAILED` (v5.29.0, #4834).
- Earlier migration (5.11 → 5.20): the `kubb:file:processed` hook was added in v5.15.3 (#4517); `kubb:files:processing:update` records no longer carry `source`, and `kubb:files:processing:end` carries `unchanged`.

## Related

- [Plugins](./plugins.md)
- [Context](./context.md)
- [Engine](./engine.md)
- [Diagnostics](../reference/diagnostics.md)
