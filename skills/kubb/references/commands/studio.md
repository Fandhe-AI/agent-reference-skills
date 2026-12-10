# kubb studio

Command that connects a project to Kubb Studio (https://kubb.studio), manages pairing and permissions, and publishes CI builds. Generation runs locally; progress and the paths of generated files are sent to Studio. `--allow-read` and other per-permission flags let you share more, such as the contents of generated files.

## Signature / Usage

```shell
kubb studio start    # in the background, like docker start
kubb studio run      # in this terminal, like docker run, for CI and containers
kubb studio stop
```

`start` runs in the background and can be kept in the terminal with `--attach` (`-a`). `run` stays in the terminal and can be sent to the background with `--detach` (`-d`). `kubb studio` without an action is `run`. In a project without pairing, `start` pairs first. `kubb studio pair` performs only that step.

During pairing, the CLI shows a code and a page, Studio returns a token after approval, and the CLI asks which permissions to grant in a list with nothing checked (answers are saved per project folder). The code is copied if `pbcopy` / `clip.exe` / `xclip` / `wl-copy` is available. Each run is logged as one line (time, command, requester, result); steps and diagnostics stay on the Studio side. Pressing `b` in an attached session moves it to the background worker.

## Actions

A positional argument selects the action. Without an action it is `run`.

| Action | Description |
| --- | --- |
| `start` | Pairs if needed, resolves permissions, and connects in the background. `--attach` keeps it in the terminal |
| `run` | Same as `start` but stays in the terminal. `--detach` sends it to the background |
| `stop` | バックグラウンドワーカーを停止（ペアリングは保持） |
| `pair` | Re-pairs this machine without a session. Saved permissions are reset |
| `unpair` | Stops the worker and discards this project's token |
| `list` | Lists all projects on this machine paired with Studio, with the runner, Studio URL, and background worker |
| `permissions` | Changes saved permissions without re-pairing. Requires an interactive terminal |
| `build` | Generates, packs, uploads, and exits. See CI integration (/docs/5.x/integrations/ci) |
| `push` | Sends an OpenAPI spec to the connected runner, which saves it and generates |

Studio can also stop the runner (runner page, `kubb_stop_runner` MCP tool, `POST /api/runners/{id}/stop`). The runner exits but the pairing remains, and `start` reconnects. Requires Kubb 5.34.0 or later.

## Options / Props

`start` and `pair` take connection flags and permission flags. `list` takes none, and `build` and `push` each have their own flags.

### Connection

| Name | Default | Description |
| --- | --- | --- |
| `--attach`, `-a` | | `start` only. Stays in this terminal instead of a background worker |
| `--config <path>`, `-c` | | Path to the config file (e.g. `./kubb.staging.ts`) |
| `--url <url>` | Paired Studio, otherwise `https://kubb.studio` | Studio URL. Plain `http://` is allowed only for `localhost` / `127.0.0.1` / `[::1]` |
| `--no-open` | | Do not open the approval page. It is never opened when a pairing code is used |
| `--log-level <level>`, `-l` | `info` | `silent` / `info` / `verbose` |

### Permissions

Each `--allow-*` flag grants one permission and defaults to off (the official Permissions page `/docs/5.x/reference/permissions` lists them). The flags defined by `packages/cli/src/commands/shared.ts` in 5.40.0 are as follows.

| Name | Description |
| --- | --- |
| `--allow-read` | Read the source of generated files |
| `--allow-read-input` | Read the parsed input spec (Kubb AST) |
| `--allow-write` | Write generated files to disk |
| `--allow-config-edit` | Studio changes plugin options in `kubb.config.ts` |
| `--allow-add` | Studio adds extensions with `kubb add` (also edits the config) |
| `--allow-update` | Studio runs `kubb update` |
| `--allow-remove` | Studio runs `kubb remove` (config edit and uninstall) |
| `--allow-input-edit` | Save the spec Studio sends (`kubb studio push` / Studio editor) and point the config `input` at it |
| `--allow-exec` | Run the formatter, linter, and `output.postGenerate` after generation |

Permissions not passed as flags are asked for on the first run; when there is no TTY they are not asked, so pass the needed flags. Flags only add permissions; to turn one off, run `kubb studio permissions` and then restart without the corresponding `--allow-*`. A running connection keeps its old permissions until restart.

### Build

`build` takes `--config` / `--url` / `--log-level` and the following flags, and does not take `--allow-*`. It signs in with the CI token in `KUBB_TOKEN`, which you create in Studio under **Settings › Integrations › CI**.

| Name | Default | Description |
| --- | --- | --- |
| `--id <id>` | Detected | Stable ID of the CI runner. Auto-detected on GitHub Actions / GitLab CI / Bitbucket Pipelines / CircleCI |
| `--base-id <id>` | Detected | `--id` of another CI runner to compare against (e.g. the base branch). Auto-detected on GitHub PR / GitLab MR |
| `--package-version <version>` | | Exact version. Must be valid semver, new, and higher than the latest release |
| `--bump <part>` | | `patch` / `minor` / `major`. Bumps the latest release |
| `--json` | `false` | Print the result as a single JSON object |

The version is determined in this order: `--package-version`, `--bump`, the `version` in the nearest `package.json` at or above the config folder (semver projects only), then a patch bump of the latest release (the next date version for date-versioned projects). PR builds become prereleases like `1.0.29-pr.42.186`. It generates like `kubb generate` and runs the formatter, linter, and `output.postGenerate`. Tarballs over 50 MB are rejected. CI rejects browser pairing, so use `build`. `build` runs `@kubb/build`, so the project needs `npm i -D @kubb/build` (same version as `kubb`).

### Push

`push` sends a new spec to the connected runner (e.g. a pipeline after a merge to `main`). The runner saves it, points the `input` in `kubb.config.ts` at it, and generates.

```shell
KUBB_TOKEN=<api-key> kubb studio push --runner <runner>
```

Without a path, it sends the file in the config `input`. For another file use `kubb studio push ./openapi.yaml --runner <runner>`. `KUBB_TOKEN` needs an organization `api` key with `runner:push` (a CI key does not work).

| Name | Default | Description |
| --- | --- | --- |
| `--runner <runner>` | `KUBB_RUNNER_ID` | ID or slug of the runner that receives the spec |
| `--entry <name>` | First of the runner | `defineConfig` entry to change and run (name or index) |
| `--json` | `false` | Print `id` / `status` / `queuePosition` / `runnerUrl` as a single JSON object |

push overwrites the spec file (`openapi.yaml`, `openapi.json` for JSON, and `openapi-<entry>.yaml` / `.json` for named or index 1+ entries) and the config `input` line. A CLI runner needs `--allow-input-edit`, a Docker runner needs `KUBB_RUNNER_ALLOW_INPUT_EDIT=true` (a managed runner already allows it); otherwise it fails with status 409. Studio accepts files only (no URL / git). It exits once the run is queued and does not wait for generation. An offline runner returns status 503.

## Environment variables

| Name | Description |
| --- | --- |
| `KUBB_HOME` | Directory for credentials, worker state, and worker logs. Default `~/.kubb` |
| `KUBB_TOKEN` | Organization CI API key for `studio build`. For `studio push`, an organization `api` key with `runner:push` |
| `KUBB_BUILD_PATH` | Where to load `@kubb/build` from when the project does not have it (`build` / `studio`) |
| `KUBB_STUDIO_PAIRING_CODE` | One-time code returned by the MCP tool `kubb_pair_runner`. Pairs without a browser (`start` / `pair`) |
| `KUBB_STUDIO_CONTROL_PORT` | Loopback port of the `start` background worker (1024-65535). Default is derived from the project folder |
| `KUBB_RUNNER_MAX_GENERATIONS` | Number of recent generations the runner keeps for Studio. Default `8` |
| `KUBB_RUNNER_MAX_GENERATIONS_MB` | Size limit (MB) of kept generations. Default `100` |

### Exit codes

| Code | When |
| --- | --- |
| `0` | Action succeeded, or moved to the background worker with `b` |
| `1` | Action failed |
| `2` | Missing or invalid flags or environment variables (`KUBB_TOKEN` unset for `studio build`, unknown flag, etc.) |
| `130` | Terminal connection detached with Ctrl+C / `SIGINT` |
| `143` | Detached with `SIGTERM` |

## Notes

- Source: https://kubb.dev/docs/5.x/reference/commands/studio (kubb@5.40.0 docs/5.x/reference/commands/studio.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `login` / `logout` became `pair` / `unpair` (5.34.0, #4912). `connect` was replaced by `run` (terminal) and `start` (background, prints the runner ID) (#4912). `snapshot` does not take `--token` and uses `KUBB_TOKEN` (5.34.0, #4921). The 5.40.0 docs and source (`packages/cli/src/commands/studio/`) have `build` / `push` / `list` and no `snapshot` / `status`, but the rename of `snapshot` to `build` and the removal of `status` are not recorded in the changelog (through 5.34.0) (not confirmed officially). `--allow-file-refs` was removed and replaced by `security: { read: { allow: ['../shared-schemas'] } }` in the config (5.29.0, #4842). `KUBB_AGENT_MAX_GENERATIONS` became `KUBB_RUNNER_MAX_GENERATIONS` (5.34.0, #4918). `kubb studio` remembers the project by the config folder and uses the same pairing when run from a subfolder (5.29.0, #4834). With `KUBB_STUDIO_PAIRING_CODE`, an MCP client pairs with the code without approval (5.28.2, #4815). `kubb studio snapshot` sent the GitHub Actions repository and PR and waited until the snapshot was saved (5.30.0, #4873).
- Source inconsistency: the official docs mention "projects paired before Kubb 5.35.0" in the description of `kubb studio list`, but the latest entry of the docs 5.x changelog is 5.34.0 and there are no 5.35.0 or later entries. In `packages/cli/src/commands/shared.ts` (5.40.0), `--allow-install` / `--allow-save-input` / `--allow-read-ast` were renamed to `--allow-add` / `--allow-input-edit` / `--allow-read-input`; the old flags still work as deprecated flags hidden from help and print a warning. No changelog entry for this rename could be found.
- `kubb_pair_runner` / `kubb_stop_runner` are tools of the Kubb Studio MCP connector (ai/studio in docs 5.x) and are distinct from the removed `kubb mcp` command (`kubb mcp` was removed in 5.32.0, see [mcp](./mcp.md)).
- Studio's plugin list and option forms are built from extension manifests (`kubb-extension.json`). On connection the runner reports the `dependencies` / `devDependencies` of `package.json`, the packages imported by `kubb.config.ts`, and those of `@kubb/adapter-oas` / `@kubb/parser-ts` / `@kubb/parser-md` / `@kubb/plugin-barrel` bundled with `kubb` that have a valid manifest. The runner imports only `@kubb/plugin-*` or installed packages whose manifest has `kind: "plugin"`. Docker runners and browser sandboxes use only the packages in the image. Plugins that cannot be run are shown as not installed with a `kubb add <id>` hint.
- Background connection: run `start` / `stop` from the project folder or below. There is one worker per project, and it is stopped before `run`. If the token is rejected, run `kubb studio pair` and then `kubb studio start`. To change the URL or config, stop and start with the new flags. When the worker log reaches 1 MiB it moves to `worker.log.1`.
- A connected CLI refreshes the token daily. Pairing also creates a key that never leaves the machine and stores it in the system keychain (macOS Keychain / Windows Credential Manager / Linux Secret Service), or next to the token if none is available. Projects paired in earlier releases have no key but still work, and `kubb studio pair` adds one. A pairing-code token is valid for 1 hour and is refreshed before it expires. The code is one-time and valid for 5 minutes; if Studio refuses it, the command exits with code 1 and `KUBB_STUDIO_REFUSED` (`invalid_grant` / `expired_token` / `access_denied`).
- `build --json` has `id` / `name` / `version` / `integrity` / `url` / `buildIdUrl` / `expiresAt` / `runnerUrl`, and when a comparison is possible also includes `changes` (the previous build of the same PR / branch) and `branchChanges` (the runner of `--base-id`, or the latest build of the base branch of the GitHub PR / GitLab MR; has `branch` and `baseFound`). Installing a build requires a separate `registry` API key. Passing `--id` disables base detection, so also pass `--base-id`. In a GitLab CI MR pipeline there is one runner per MR, and one runner per branch for branches.

## Related

- [generate](./generate.md)
- [add](./add.md)
