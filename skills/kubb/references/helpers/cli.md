# Commands

## Signature / Usage

The `kubb` CLI generates code from a [configuration](../reference/configuration.md) and manages extensions from the [extension registry](https://kubb.dev/extensions). `kubb` alone runs `kubb generate`.

```shell [Usage]
kubb <command> [options]
```

### Commands

| Command                                                          | What it does                                  |
| ---------------------------------------------------------------- | --------------------------------------------- |
| [`kubb init`](../commands/init.md)                 | Set up a config and plugins, then generate.   |
| [`kubb generate [input]`](../commands/generate.md) | Generate code from `kubb.config.ts`.          |
| [`kubb validate <input>`](../commands/validate.md) | Check a spec without generating.              |
| [`kubb add [ids...]`](../commands/add.md)          | Install extensions from the registry.         |
| [`kubb update [ids...]`](../commands/update.md)    | Update extensions to the pinned version.      |
| [`kubb remove [ids...]`](../commands/remove.md)    | Remove plugins or parsers and uninstall them. |
| [`kubb studio [action]`](../commands/studio.md)    | Connect the project to Kubb Studio.           |

## Options / Props

### Global flags

| Flag        | Alias | What it does                                   |
| ----------- | ----- | ---------------------------------------------- |
| `--help`    | `-h`  | Print help. `kubb --help` lists every command. |
| `--version` | `-v`  | Print the CLI version.                         |

## Notes

- The CLI package is `kubb`; install it as a dev dependency (see [installation](../getting-started/installation.md)).
- Migration (5.40 → 5.42): `kubb self-update` was removed (5.41.6, #5009), and `kubb search` / `kubb list` were removed (5.41.7, #5030). `--reporter` was removed (5.41.6, #5012). `KUBB_TOKEN` is also read by `studio push`, and `KUBB_RUNNER_ID` is listed. `kubb mcp` was removed in 5.32.0 ([mcp.md](./mcp.md)).
- Source: https://kubb.dev/docs/5.x/reference/commands (kubb@5.42.0 docs/5.x/reference/commands/index.md, retrieved 2026-12-23)

### Extension commands

`add`, `update`, and `remove` share these rules.

#### Registry ids

An id is `<owner>/<slug>`, such as `acme/plugin-graphql`. A bare `<slug>` means `kubb-labs/<slug>`. Both parts are lowercase letters and digits joined by single hyphens. For an unknown id, `add` and `remove` print `No extension named <id>` and up to three close ids.

#### Versions

An npm pin installs as `<package>@<version>`, a GitHub release pin as `github:<owner>/<repo>#<commit>`. `add` and `update` refuse extensions incompatible with the installed Kubb or Node.js.

#### Project files

| What                 | Where the commands find it                                                                                                                                                                                                        |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Installed extensions | `dependencies` and `devDependencies` in the current folder's `package.json`.                                                                                                                                                      |
| Config file          | `--config`, or [the config search](../reference/configuration.md). With several entries, `add` and `remove` edit the first.                                                                           |
| Package manager      | `npm`, `pnpm`, `yarn`, or `bun`, from `packageManager`, a lockfile, or the `npm` default. Extensions install as dev dependencies, [runtime libraries](../commands/add.md) as dependencies. |

### Environment variables

| Variable                         | Read by                       | What it does                                                                                                                            |
| -------------------------------- | ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `KUBB_DISABLE_TELEMETRY`         | all                           | `1` or `true` turns off telemetry and its notice. `DO_NOT_TRACK` does the same.                                                         |
| `KUBB_DEBUG`                     | all                           | `1` or `true` adds source maps to stack traces. Slows startup.                                                                          |
| `CI`                             | all                           | Any value but `false` or `0`, or a provider variable such as `GITHUB_ACTIONS`: plain output, no update check or Studio browser pairing. |
| `KUBB_HOME`                      | all                           | Folder for update checks and Studio credentials, state, and log. Default: `~/.kubb`.                                                    |
| `KUBB_REGISTRY`                  | `init`, extension commands    | Registry URL: `https://`, or `http://` only on `localhost`, `127.0.0.1` or `[::1]`. Default: `https://kubb.dev/registry`.               |
| `KUBB_TOKEN`                     | `studio build`, `studio push` | CI token for `build`, or an organization API key with `runner:push` for `push`.                                                         |
| `KUBB_RUNNER_ID`                 | `studio push`                 | Runner that takes the spec without `--runner`.                                                                                          |
| `KUBB_BUILD_PATH`                | `studio`, `studio build`      | Folder whose `node_modules` holds `@kubb/build` when the project has none. The GitHub Action sets it.                                   |
| `KUBB_STUDIO_PAIRING_CODE`       | `studio start`, `run`, `pair` | [Pairs without a browser](../commands/studio.md), even in CI.                                            |
| `KUBB_STUDIO_CONTROL_PORT`       | `studio start`                | Worker loopback port, 1024 to 65535. Default: derived from the project folder.                                                          |
| `KUBB_RUNNER_MAX_GENERATIONS`    | `studio`                      | Recent generations kept for Studio. Default: `8`.                                                                                       |
| `KUBB_RUNNER_MAX_GENERATIONS_MB` | `studio`                      | Their size cap in MB. Default: `100`.                                                                                                   |

### Exit codes

| Code  | When                                                                                                                                                   |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `0`   | Success.                                                                                                                                               |
| `1`   | Failure, or out of date for [`kubb generate --check`](../commands/generate.md).                                               |
| `2`   | A flag, argument, or environment variable is missing or invalid. See [`KUBB_INVALID_ARGUMENT`](../reference/diagnostics.md). |
| `130` | Ctrl+C or `SIGINT`.                                                                                                                                    |
| `143` | `SIGTERM`.                                                                                                                                             |

## Related

- [init](../commands/init.md)
- [generate](../commands/generate.md)
- [telemetry](../getting-started/telemetry.md)
