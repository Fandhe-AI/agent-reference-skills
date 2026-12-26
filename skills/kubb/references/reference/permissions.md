# Runner permissions in Kubb Studio

## Signature / Usage

Reference for the permissions a Kubb Studio runner grants. Each --allow flag of kubb studio, what it lets Studio do, and how to turn one off.

A permission lets [Kubb Studio](https://kubb.studio) do one thing on the machine that runs [`kubb studio`](../commands/studio.md). The runner reports and enforces them, so Studio cannot turn one on. [Security](security.md) covers which files and hosts a spec's `$ref` may read.

## Options / Props

### Flags

Each permission is off by default. On a local runner, a flag turns one on. On a self-hosted runner, its environment variable set to `true` does. The CLI asks once per project folder for each permission you pass no flag for. It does not ask in CI, outside an interactive terminal, or on a runner that an MCP client paired with a one-time code.

```shell
npx kubb studio start --allow-read --allow-write
```

| Flag | Docker variable | Lets Studio |
| --- | --- | --- |
| `--allow-read` | `KUBB_RUNNER_ALLOW_READ` | Read generated file contents, including files in `output.path` on connect. Without it, Studio sees only paths. |
| `--allow-read-input` | `KUBB_RUNNER_ALLOW_READ_INPUT` | Read the OpenAPI document a run generated from, as Kubb parsed it |
| `--allow-write` | `KUBB_RUNNER_ALLOW_WRITE` | Write generated files to disk |
| `--allow-config-edit` | `KUBB_RUNNER_ALLOW_CONFIG_EDIT` | Edit `kubb.config.ts` from the editor, such as plugin options. It can never change [`security`](security.md). |
| `--allow-add` | `KUBB_RUNNER_ALLOW_ADD` | Run `kubb add`, which installs extensions and their runtime libraries and adds them to the config |
| `--allow-update` | `KUBB_RUNNER_ALLOW_UPDATE` | Run `kubb update`, which updates extensions and their runtime libraries, not the config |
| `--allow-remove` | `KUBB_RUNNER_ALLOW_REMOVE` | Run `kubb remove`, which also removes extensions from the config |
| `--allow-input-edit` | `KUBB_RUNNER_ALLOW_INPUT_EDIT` | Save a spec that `kubb studio push`, the API, or an MCP client sends, and set `input` to the saved spec |
| `--allow-exec` | `KUBB_RUNNER_ALLOW_EXEC` | Run the formatter, the linter, and `output.postGenerate` |

A permission includes the config change its action makes. For example, `--allow-add` adds an extension to the config without `--allow-config-edit`.

In the editor, you can change the input only on a Cloud Runner, which has `--allow-input-edit` set. On a local or self-hosted runner, the editor shows the input read-only, because the runner reads it from `input` in `kubb.config.ts`.

With `--allow-input-edit`, the runner saves a spec that arrives as a document to `openapi.yaml`, or to `openapi.json` for JSON. For a later entry of a config with several entries, the file is `openapi-<entry>`. A URL or a file in a git repository goes into `input` as is. Kubb refuses a private host, such as `localhost`.

The runner keeps recent generations up to the [`KUBB_RUNNER_MAX_GENERATIONS`](../helpers/cli.md) caps, plus the initial output.

## Notes

- Migration (5.40 → 5.42): the old flags `--allow-install` / `--allow-save-input` / `--allow-read-ast` were removed and no longer work (5.41.6, #5010). Use `--allow-add` / `--allow-input-edit` / `--allow-read-input`.
- Migration (5.20 → 5.40): the 5.20 page used `--allow-install` / `--allow-save-input` / `--allow-read-ast`. The new names are `--allow-add` (formerly `--allow-install`), `--allow-input-edit` (formerly `--allow-save-input`) and `--allow-read-input` (formerly `--allow-read-ast`). `--allow-update` / `--allow-remove` keep the same names. The renames from 5.35 on are not in the docs changelog (which ends at v5.34.0); they come from the docs diff 5.20 → 5.40 and the `@kubb/cli` dist. `--allow-file-refs` was removed in 5.29.0 and replaced by the `security` option (#4842)
- Migration (5.20 → 5.40): Kubb Studio calls an agent a runner. The `Agent*` exports were renamed to `Runner*`, and `KUBB_AGENT_MAX_GENERATIONS` to `KUBB_RUNNER_MAX_GENERATIONS`. To upgrade, rename the environment variable and redo `kubb studio pair` in each project (#4918, 5.34.0)
- Source: https://kubb.studio/docs/runners/permissions (retrieved 2026-12-26; converted from the rendered page, which has no version pin). The former https://kubb.dev/docs/5.x/reference/permissions answers with a 301 redirect to it.

### Each runner type

How you turn a permission on depends on the runner type.

| Runner | Turn a permission on |
| --- | --- |
| Local | Start it with a flag, such as `--allow-write` |
| Self-hosted | Set the matching variable, such as `KUBB_RUNNER_ALLOW_WRITE=true` for `--allow-write` |
| Cloud Runner | It keeps the permissions you picked when you created it |

### Turn a permission off

A flag can only turn a permission on, and a running connection keeps the permissions it started with. To turn one off on a local runner:
- Run `kubb studio permissions` in the project folder, in an interactive terminal. The CLI lists the permissions, and you clear the one to turn off. The CLI saves your answers.
- Run `kubb studio stop`, then `kubb studio start` without that `--allow-*` flag. If you started the runner with `--url` or `--config`, pass them again.

On a self-hosted runner, remove the variable and recreate the container. A Cloud Runner keeps the permissions you picked when you created it.

`kubb studio pair` keeps the saved permissions only when it pairs the same runner at the same Studio URL.

## Related

- [Security](./security.md)
- [kubb studio](../commands/studio.md)
