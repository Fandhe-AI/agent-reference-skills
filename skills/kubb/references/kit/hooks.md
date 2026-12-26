# Kit: Lifecycle hooks

## Signature / Usage

Each build phase fires a `kubb:*` hook on one emitter, typed by `KubbHooks`, and Kubb awaits each handler. [Architecture](../guides/architecture.md#lifecycle) explains the lifecycle.

### Listening

Add a listener before `build()` with `kubb.hooks.hook(name, handler)` on a [`createKubb`](./engine.md#createkubb) instance. It returns a remover, and gets every hook except `kubb:plugin:setup` and the [visit hooks](#visit-hooks), which only a plugin's [`hooks`](./plugins.md) map gets.

```ts
kubb.hooks.hook('kubb:plugin:end', ({ plugin, duration }) => {
  console.log(`${plugin.name} finished in ${duration}ms`)
})
```

### Generation run

Only `.generate()` fires these, not `.build()` or `.safeBuild()`, and only the CLI fires `lifecycle`.

| Hook                                 | Payload                                                            | Fires                                                                   |
| ------------------------------------ | ------------------------------------------------------------------ | ----------------------------------------------------------------------- |
| `kubb:lifecycle:start`               | `{ version }`                                                      | CLI only, before the first config.                                      |
| `kubb:generation:start`              | `{ config }`                                                       | Before setup.                                                           |
| `kubb:setup:start`, `kubb:setup:end` | none                                                               | Around the driver and storage setup. `end` also fires when setup fails. |
| `kubb:generation:end`                | `{ config, storage, status, diagnostics, filesCreated, hrStart }`  | After the output passes.                                                |
| `kubb:generation:summary`            | `{ duration, fileCount, failedPlugins, status, errors, warnings }` | Right after `kubb:generation:end`. `duration` is in milliseconds.       |
| `kubb:lifecycle:end`                 | none                                                               | CLI only, after the last config.                                        |

### Build pipeline

`.generate()`, `.build()`, and `.safeBuild()` all fire these hooks.

| Hook                                                       | Payload                                                                   | Fires                                                                                            |
| ---------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| `kubb:plugin:setup`                                        | [`KubbPluginSetupContext`](./plugins.md#setup-context) | Once per plugin, after its `setup`, before `kubb:build:start`.                                   |
| `kubb:build:start`                                         | `{ config, adapter, meta, nodeCounts, getPlugin, files, upsertFile }`     | When the AST is ready, before plugins run. Skipped when no adapter parsed input.                 |
| `kubb:plugin:start`                                        | `{ plugin }`                                                              | Before a plugin's templates run.                                                                 |
| `kubb:generate:schema`, `kubb:generate:operation`          | `(node, ctx)`                                                             | For each node the plugin keeps, after its templates of that kind.                                |
| `kubb:generate:operations`                                 | `(nodes, ctx)`                                                            | Once, with every kept operation, after the `Operations` templates.                               |
| `kubb:plugin:end`                                          | `{ plugin, duration, success, error, config, files, upsertFile }`         | After a plugin finishes.                                                                         |
| `kubb:plugins:end`                                         | `{ config, files, upsertFile }`                                           | After every plugin, before storage. Add aggregate files, such as barrels, here.                  |
| `kubb:files:processing:start`, `kubb:files:processing:end` | `{ files }`, `{ files, unchanged }`                                       | Around writing. `unchanged` lists unchanged paths.                                               |
| `kubb:files:processing:update`                             | `{ files }`                                                               | As files are written, with progress records (`{ processed, total, percentage, file, config }`).  |
| `kubb:file:processed`                                      | `{ file, source, stored }`                                                | After each file is printed and handed to storage. See [File hook payloads](#file-hook-payloads). |
| `kubb:build:end`                                           | `{ files, config, outputDir }`                                            | After every file is written and the adapter has settled.                                         |

`kubb:generate:*` fire only for a `kubb/kit` plugin with templates of that kind, when an adapter parsed input.

### Output passes

After an error-free build, `.generate()` with `fsStorage` fires these for each pass set in `output.format`, `output.lint`, or `output.postGenerate`.

| Hook                                       | Payload                                       | Fires                                                                                    |
| ------------------------------------------ | --------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `kubb:format:start`, `kubb:format:end`     | none                                          | Around the formatter.                                                                    |
| `kubb:lint:start`, `kubb:lint:end`         | none                                          | Around the linter.                                                                       |
| `kubb:commands:start`, `kubb:commands:end` | none                                          | Around the `postGenerate` commands. `end` also fires when the run aborts between them.   |
| `kubb:command:start`                       | `{ id, command, name, args }`                 | Before one command.                                                                      |
| `kubb:command:line`                        | `{ id, line }`                                | For each output line of a command.                                                       |
| `kubb:command:end`                         | `{ id, command, name, args, success, error }` | After one command. A failed command also carries `stdout`, `stderr`, and its `exitCode`. |

### Messaging

These fire at any point.

| Hook                                     | Payload             | Fires for                                                                  |
| ---------------------------------------- | ------------------- | -------------------------------------------------------------------------- |
| `kubb:info`, `kubb:success`, `kubb:warn` | `{ message, info }` | A message, a completed step, or a problem that does not fail the build.    |
| `kubb:error`                             | `{ error, meta }`   | An error without a diagnostic code, so its stack survives.                 |
| `kubb:diagnostic`                        | `{ diagnostic }`    | A coded [diagnostic](../reference/diagnostics.md) or an update notice. |

### Less common cases

#### Hook listener scope

A plugin's `hooks` map gets the hooks from `kubb:setup:end` to `kubb:build:end`:

- Kubb adds the listeners during setup and removes them when the build ends. They never get the `lifecycle` and `generation` hooks or the output passes.
- Kubb calls the plugin's own `kubb:plugin:setup` directly.
- Each listener gets a [context](./context.md#where-code-runs) as `this`.
- When one throws, Kubb reports [`KUBB_PLUGIN_FAILED`](../reference/diagnostics.md#kubb_plugin_failed) for its plugin, and the others still run and write files.
- `.generate()` and the bundler plugins skip `kubb:lifecycle:start`.

#### Visit hooks

A plugin's `hooks` map can also hold visit hooks, called for that plugin only while Kubb walks the input, never through `kubb.hooks`.

| Hook                          | Payload       | Fires                              |
| ----------------------------- | ------------- | ---------------------------------- |
| `kubb:plugin:visit:start`     | `(ctx)`       | Once, before the first schema.     |
| `kubb:plugin:visit:schema`    | `(node, ctx)` | Per schema, before the operations. |
| `kubb:plugin:visit:operation` | `(node, ctx)` | Per operation.                     |
| `kubb:plugin:visit:end`       | `(ctx)`       | Once, after the last operation.    |

- `ctx` is the template context without `resolver`, `getResolver`, per-node `options`, `printer`, `file`, and `from`. Composables work.
- Each node reaches every plugin, in order, before the walk moves on. A `kubb/kit` plugin runs its templates first.
- A throwing visit hook stops its plugin with `KUBB_PLUGIN_FAILED`, naming the node. Other plugins finish.

#### File hook payloads

| `kubb:file:processed` field | Holds                                                                                           |
| --------------------------- | ----------------------------------------------------------------------------------------------- |
| `file`                      | The `FileNode`.                                                                                 |
| `source`                    | The printed text, before the storage trims it and before any output pass.                       |
| `stored`                    | The storage's previous content at that path, or `null` when empty or `output.clean` emptied it. |

## Notes

- Migration (5.40 → 5.42): the deprecated `kubb:hooks:*` and `kubb:hook:*` events are removed; listen to `kubb:commands:*` and `kubb:command:*`, which carry the same payloads (5.42.0, #5041).
- Migration (5.20 → 5.40): the plugin visit hooks `kubb:plugin:visit:start` / `:schema` / `:operation` / `:end` were added in v5.23.2 (#4697). The `postGenerate` hooks `kubb:hooks:start`, `kubb:hook:start`, `kubb:hook:line`, `kubb:hook:end`, `kubb:hooks:end` are renamed `kubb:commands:start`, `kubb:command:start`, `kubb:command:line`, `kubb:command:end`, `kubb:commands:end` (the old names were removed in 5.42.0; `runHook` becomes `runCommand`, v5.29.0, #4837). The `kubb:generate:*` hooks fire after the plugin's `Schema` / `Operation` / `Operations` templates. A plugin that throws now fails only itself with `KUBB_PLUGIN_FAILED` (v5.29.0, #4834).
- Migration (5.11 → 5.20): the `kubb:file:processed` hook was added in v5.15.3 (#4517); `kubb:files:processing:update` records no longer carry `source`, and `kubb:files:processing:end` carries `unchanged`.
- Source: https://kubb.dev/docs/5.x/reference/kit/hooks (`docs/5.x/reference/kit/hooks.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [Plugins](./plugins.md)
- [Context](./context.md)
- [Engine](./engine.md)
- [Diagnostics](../reference/diagnostics.md)
