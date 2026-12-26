# kubb remove

## Signature / Usage

`kubb remove` deletes plugins or parsers from `kubb.config.ts`, after a preview and confirmation, and uninstalls their packages. See [Extension commands](../helpers/cli.md#extension-commands).

```shell [Usage]
kubb remove [ids...] [options]
```

### Examples

```shell [Terminal]
kubb remove plugin-zod plugin-faker     # two plugins, one after the other
kubb remove plugin-zod --no-uninstall   # keep the package installed
```

```text [Output]
◇  Plugin plugin-zod v5.13.0
│  Config    kubb.config.ts
│    - import { pluginZod } from '@kubb/plugin-zod'
│    - pluginZod({ output: { path: 'zod' } }),
│  Uninstalls @kubb/plugin-zod
```

### Pick extensions

Without ids, `kubb remove` lists installed registry extensions like the [`kubb add` picker](./add.md#pick-extensions), except adapters and those that ship with `kubb`. Picking nothing ends with `Remove canceled`, and with nothing to pick the summary says `No installed extensions to remove`.

The list needs a terminal. Without ids, `--yes` or a run outside a terminal, such as in CI, exits with code 2.

### What it removes

`kubb remove` drops the call and its unused import, and leaves the generated files on disk. With [`output.clean`](../reference/configuration.md#outputclean), the next `kubb generate` removes them.

| It refuses to remove                   | Why, and the fix                       |
| -------------------------------------- | -------------------------------------- |
| The adapter                            | A config needs one. Change it by hand. |
| The last parser                        | A config needs at least one.           |
| An extension another plugin depends on | Remove that plugin first.              |

A plugin that only [`requires`](../kit/manifest.md#requires) a capability does not block removing the plugin that provides it. Check that another plugin in the config still provides it.

Only plugins that run count, so a plugin Kubb Studio switched off does not block.

### Exit codes

| Code | When                                                                                                                                |
| ---- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `0`  | The extensions are removed, are not in the project, or a prompt was canceled.                                                       |
| `1`  | An id is not in the registry, no config is found, an extension cannot be removed, or the uninstall fails.                           |
| `2`  | An id is not `owner/slug` or `slug` (nothing is removed), no id is passed with `--yes` or outside a terminal, or a flag is unknown. |

With several ids, a failing id sets the exit code, and later ids still run.

### Less common cases

- `@kubb/parser-ts`, `@kubb/parser-md`, and `@kubb/plugin-barrel` ship with `kubb`, so they leave the config but stay installed.
- A package that another config entry still imports stays installed.
- `kubb remove` also removes a call that Kubb Studio switched off.

## Options / Props

### Arguments

| Argument   | What it does                                                                                                            |
| ---------- | ----------------------------------------------------------------------------------------------------------------------- |
| `[ids...]` | The [registry ids](../helpers/cli.md#registry-ids). Without ids, the CLI asks you to [pick extensions](#pick-extensions). |

Several ids are removed in turn, each before the plugins it needs, with its own preview and summary. Other ids keep your order. Answering no keeps that plugin and skips the ids it needs. Ctrl+C or Esc stops the run.

### Options

| Flag             | Default | What it does                                          |
| ---------------- | ------- | ----------------------------------------------------- |
| `--config`, `-c` |         | Path to the Kubb config to edit.                      |
| `--yes`, `-y`    | `false` | Skip the confirmation. Needs an id.                   |
| `--no-uninstall` |         | Edit the config only and keep the package installed.  |
| `--dry-run`      | `false` | Show what would be uninstalled or written, then stop. |

## Notes

- Migration (5.40 → 5.42): only a plugin that another plugin lists in `dependencies` blocks removal; being the only provider of a capability no longer does (5.41.6, #5010).
- Migration (5.11 → 5.20): `kubb remove <id>` and the Studio `--allow-remove` permission were added in 5.13.1 (@kubb/cli, #4431). The 5.13.x changelog (#4435) says `kubb remove` ignores plugins Studio switched off, while the 5.20.0 docs state that it deletes a plugin or parser from the config also when Studio switched it off; both statements are kept as published, and the 5.20.0 docs describe the current behavior
- Migration (5.20 → 5.40): `kubb remove` takes several ids, and without ids opens a searchable list to pick several installed extensions (5.33.1, @kubb/cli, #4909). Exit code 2 now covers an id that is not `owner/slug` or `slug`, a missing id with `--yes` or outside a terminal, and an unknown flag (5.33.0, #4905).
- Source: https://kubb.dev/docs/5.x/reference/commands/remove (`docs/5.x/reference/commands/remove.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [add](./add.md)
- [update](./update.md)
