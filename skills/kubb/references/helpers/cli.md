# kubb（CLI）

The Kubb CLI tool that generates code from an OpenAPI spec (Kubb 5.40.0 / docs 5.x reference/commands). The CLI package is named `kubb` (the v4 `@kubb/cli` is not needed). The `kubb` package bundles the CLI, the core runtime, the OpenAPI adapter, and the TypeScript/TSX/Markdown parsers.

## インストール

```bash
npm install --save-dev kubb
pnpm add -D kubb
bun add -d kubb
yarn add -D kubb
```

You can also start the wizard directly with `npx kubb init`. For details on each command, see the commands category ([init](../commands/init.md) / [generate](../commands/generate.md) / [validate](../commands/validate.md) / [studio](../commands/studio.md) / [add](../commands/add.md) / [update](../commands/update.md) / [list](../commands/list.md) / [search](../commands/search.md) / [remove](../commands/remove.md) / [self-update](../commands/self-update.md)).

## コマンド一覧（v5）

```text
USAGE:
  kubb <command> [options]
```

`kubb` with no arguments runs `kubb generate`. `kubb --help` shows all commands and the `generate` options.

| コマンド | 説明 |
|---------|------|
| `kubb init` | 設定の作成・プラグインのインストール・最初の生成まで行う対話ウィザード。`--input` / `--output` / `--plugins` でプロンプトをスキップ |
| `kubb generate [input]` (or `kubb`) | Runs the code generation pipeline based on `kubb.config.ts`. Default command |
| `kubb validate <input>` | Validates the spec with the configured adapter, without generating |
| `kubb add [ids...]` | Installs plugins / adapters / parsers from the Kubb registry at reviewed versions. Plugins / parsers are added to `kubb.config.ts`; for an adapter, the code to add is printed |
| `kubb update [ids...]` | Updates installed extensions to the versions pinned by the registry |
| `kubb list` | Lists installed extensions and whether updates are available |
| `kubb search <query>` | Searches the registry for plugins / adapters / parsers by keyword |
| `kubb remove [ids...]` | Removes plugins / parsers from `kubb.config.ts` and uninstalls their packages |
| `kubb studio [action]` | Connects the project to Kubb Studio |
| `kubb self-update` | Updates the Kubb CLI to the latest version |

各コマンドは `--help` で詳細を表示する（`kubb --help`、`kubb add --help` など）。

### Common rules for the extension commands (add / update / list / search / remove)

- A registry id is `<owner>/<slug>` (for example `acme/plugin-graphql`). A bare `<slug>` (`plugin-zod`) means `kubb-labs/<slug>`. Both parts join lowercase letters and digits with single hyphens; any other form is an error. For an unknown id, `add` / `remove` print `No extension named <id>` and up to 3 similar ids.
- A version is installed as `<package>@<version>` for an npm version, or `github:<owner>/<repo>#<commit>` for a GitHub release. `add` / `update` reject an extension that does not support the installed Kubb or Node.js.
- Installed extensions are looked up in `dependencies` / `devDependencies` of the `package.json` in the current folder. The config is `--config`, or else the discovery rules (How Kubb loads a config in configuration). With multiple config entries, `add` / `remove` edit the first entry. The package manager is the `packageManager` field of `package.json`, then the lockfile, otherwise `npm` (`npm` / `pnpm` / `yarn` / `bun`). `add` / `init` / `update` install the extension as a dev dependency and the plugin's runtime libraries (`runtimeDependencies`) as dependencies.

### `kubb init`

```bash
npx kubb init
```

| オプション | デフォルト | 説明 |
|-----------|----------|------|
| `-y, --yes` | `false` | Skips all prompts and confirmation displays and uses the defaults. Overwrites an existing `kubb.config.ts` |
| `-i, --input <path>` | `./openapi.yaml` (first spec found) | Path to the OpenAPI spec |
| `-o, --output <path>` | `./src/gen` | 生成先ディレクトリ |
| `--plugins <ids>` | `plugin-ts` | Comma-separated registry ids or short names of the plugins to install (such as `ts,zod`). An id not in the registry stops `kubb init` |
| `--dry-run` | `false` | Previews the wizard without installing packages, writing files, or generating |

### `kubb generate`

```bash
kubb generate [OPTIONS] [input]
npx kubb generate ./openapi.yaml
```

| オプション | デフォルト | 説明 |
|-----------|----------|------|
| `[input]` | — | OpenAPI ファイルパス・URL・git 入力（`git+<repo>#<ref>:<path>`）。config の `input` を上書き |
| `-c, --config <path>` | — | 設定ファイルのパス |
| `-l, --log-level <level>` | `info` | `silent` / `info` / `verbose` |
| `-w, --watch` | `false` | ローカルの入力ファイル変更時に再生成（URL / git 入力は 1 回のみ） |
| `--verbose` | `false` | Overrides the log level to `verbose` |
| `-s, --silent` | `false` | ログレベルを `silent` に上書き |
| `--reporter <names>` | `cli` | Comma-separated reporters (`cli` / `json` / `file` / `html`). Overrides `config.reporters` |
| `--dry-run` | `false` | Previews without writing files |
| `--check` | `false` | Writes nothing; exits with code 1 if the generated files on disk are out of date |
| `--force` | `false` | Generates, formats, and lints even when up to date |
| `--no-lockfile` | `false` | Does not read or write `kubb-lock.json` |

See [generate](../commands/generate.md) for details.

### `kubb validate`

```bash
kubb validate <input>
```

`<input>` (required) is the path, URL, or git input of the spec to validate. It is validated with the config's adapter (`@kubb/adapter-oas` when there is no config); `--config` / `-c` selects the config and `--reporter cli|json` selects the report. Exits with code 1 if the spec is invalid.

### `kubb studio`

Connects the project to Kubb Studio so you can generate from the browser. `[action]` is `start` (background) / `run` (terminal, the default when no action is given) / `stop` / `pair` / `unpair` / `list` / `permissions` / `build` / `push`. Permissions can be omitted with the `--allow-*` flags (`--allow-read` / `--allow-read-input` / `--allow-write` / `--allow-config-edit` / `--allow-add` / `--allow-update` / `--allow-remove` / `--allow-input-edit` / `--allow-exec`); `--url` sets the Studio URL and `--no-open` does not open the approval page. See [studio](../commands/studio.md) for details.

## Global flags

| Flag | Alias | Default | Description |
|--------|-----------|-----------|------|
| `--help` | `-h` | `false` | Command help (such as `kubb add --help`) |
| `--version` | `-v` | `false` | CLI version |

## 環境変数

| Variable | Used by | Description |
|------|-------------|------|
| `KUBB_DISABLE_TELEMETRY` | All commands | Disables anonymous usage telemetry and notices (`1` or `true`) |
| `DO_NOT_TRACK` | All commands | Same as `KUBB_DISABLE_TELEMETRY` |
| `KUBB_DEBUG` | All commands | Enables source maps so stack traces map to the original sources (`1` or `true`). Slows startup |
| `CI` | All commands | Any value other than `false` / `0` is treated as a CI run: plain output, no update check, no browser pairing for Studio (`KUBB_STUDIO_PAIRING_CODE` still works). Provider variables such as `GITHUB_ACTIONS` / `GITLAB_CI` also apply |
| `KUBB_HOME` | All commands | Folder for the update check and Studio credentials, worker state, and logs. Default `~/.kubb` |
| `KUBB_REGISTRY` | `init` / `add` / `update` / `list` / `search` / `remove` | Registry base URL. `https://`, or `http://` for `localhost` / `127.0.0.1` / `[::1]`. Default `https://kubb.dev/registry` |
| `KUBB_TOKEN` | `studio build` | The organization's CI API key |
| `KUBB_BUILD_PATH` | `studio build` / `studio` | Folder to load `@kubb/build` from when the project does not have it |
| `KUBB_STUDIO_PAIRING_CODE` | `studio start` / `studio pair` | One-time pairing code. Pairs without a browser |
| `KUBB_STUDIO_CONTROL_PORT` | `studio start` | Loopback port of the background worker (1024 to 65535) |
| `KUBB_RUNNER_MAX_GENERATIONS` | `studio` | Number of recent generations the runner keeps for Studio. Default `8` |
| `KUBB_RUNNER_MAX_GENERATIONS_MB` | `studio` | Size cap for the kept generations (MB). Default `100` |

## Exit codes

| Code | Condition |
|-------|------|
| `0` | The command succeeded |
| `1` | The command failed |
| `2` | A flag, argument, or environment variable is missing or invalid (such as an unknown flag). Kept separate so `kubb generate --check` can use `1` for "out of date" |
| `130` | Ctrl+C or `SIGINT` |
| `143` | `SIGTERM` |

## Notes

- v5 has 10 commands (init / generate / validate / studio / add / update / list / search / remove / self-update). The old `kubb start` (SSE streaming server) and `kubb agent` are not in the current command list. `kubb mcp` was removed in 5.32.0 ([mcp.md](./mcp.md))
- `kubb generate --debug` は v5 で削除され `--reporter file` に置き換わった（migration-guide.md）
- Telemetry is sent after each command run. No notice is shown when an AI coding agent runs it (5.32.0, #4896). Disable it with `KUBB_DISABLE_TELEMETRY=1` (see [telemetry.md](../getting-started/telemetry.md))
- Migration (5.20 → 5.40): `kubb studio login` / `logout` became `pair` / `unpair`, and `connect` became `run` / `start` (5.34.0, #4912). camelCase flags were removed and only kebab-case remains (`--log-level`, `kubb update --dry-run`); the `--token` flag of `kubb studio snapshot` was also removed, so use `KUBB_TOKEN` (5.34.0, #4921). `kubb search` was added (5.34.0, #4912). `kubb add` / `kubb remove` support multiple ids and a searchable selection list (5.33.1, #4909). `kubb add` / `init` / `update` install `runtimeDependencies` (5.33.0, #4902). Invalid arguments exit with code 2, and `kubb studio` exits with 130 on Ctrl+C and 143 on `SIGTERM` (5.33.0, #4905). `kubb generate` gained `kubb-lock.json` and `--check` / `--force` / `--no-lockfile` (5.26.0 to 5.27.0, #4787 / #4791 / #4802). `kubb mcp` / `@kubb/mcp` / the Claude Code plugin were removed (5.32.0, #4895).
- Source: https://kubb.dev/docs/5.x/reference/commands/ (docs/5.x/reference/commands/index.md of kubb@5.40.0, retrieved 2026-12-10)
- The package heading in `packages/cli/README.md` is `@kubb/cli`, but the docs 5.x install steps use `kubb` (`packages/cli/package.json` is 5.40.0, and the `bin` of the `kubb` package is `kubb: bin/kubb.js`)

## Related

- [mcp.md](./mcp.md)
- [telemetry.md](../getting-started/telemetry.md)
- [installation.md](../getting-started/installation.md)
