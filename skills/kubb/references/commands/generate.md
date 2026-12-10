# kubb generate

`kubb.config.ts` を読み込みコード生成パイプラインを実行するコマンド。デフォルトコマンドのため、引数なしの `kubb` も同じ動作になる。

## Signature / Usage

```shell
kubb generate                  # input from the config
kubb generate ./petStore.yaml  # this spec instead
```

## Arguments

| Name | Description |
| --- | --- |
| `[input]` | Swagger/OpenAPI ドキュメントのパス・URL・git 入力（`git+<repo>#<ref>:<path>`）（任意）。config の `input` を上書きする |

## Options / Props

| Name | Default | Description |
| --- | --- | --- |
| `--config <path>`, `-c` | | Path to the config file (e.g. `./kubb.staging.ts`) |
| `--log-level <level>`, `-l` | `info` | `silent` / `info` / `verbose`. `verbose` shows plugin timings |
| `--silent`, `-s` | `false` | Same as `--log-level silent` |
| `--verbose` | `false` | Same as `--log-level verbose` |
| `--reporter <names>` | `cli` | Comma-separated reporters (`cli` / `json` / `file` / `html`). Overrides `config.reporters` |
| `--watch`, `-w` | `false` | Regenerate whenever a local `input` file changes |
| `--dry-run` | `false` | Preview the run. Writes no files and does not run format, lint, or `output.postGenerate` |
| `--check` | `false` | Writes nothing; exits with code `1` if the generated files on disk are stale. Use in CI to verify that spec / config changes came with regeneration |
| `--force` | `false` | Generate, format, and lint even if the run is up to date |
| `--no-lockfile` | `false` | Generate without reading or writing `kubb-lock.json` |

`--watch` watches only local `input` files. URL or git inputs are generated just once. In an interactive terminal, press `r` to rebuild and `q` to quit. Files referenced by `$ref` (such as `schemas/Pet.yaml`) are not watched, so press `r` or rerun after editing them. When a rebuild finishes, an interactive terminal shows one line with the duration and the change in the number of schemas / operations, followed by the changed files. `SIGINT` / `SIGTERM` stop watching, write the reports, and exit with code 130 / 143. Reporters write once when watching ends, so `--watch --reporter json` emits a single JSON covering all builds.

### Check mode

```shell
kubb generate --check   # exit 1 when a file is out of date
```

It generates in memory and compares with the files on disk, and does not run formatters or linters. A file is up to date if either: the file on disk matches the generated text, or `kubb-lock.json` lists the file and its hash matches both the generated text and the file on disk. `kubb-lock.json` is not needed when there is no `output.format` / `output.lint` / `output.postGenerate`. `--check` cannot be combined with `--watch`, and the config needs the default `fs` storage. It does not fail on a formatter version change or settings change, so run `kubb generate --force` after such changes. It differs from `--dry-run` in the exit code when files would change (`--dry-run` exits `0`, `--check` exits `1`) and in whether stale files are listed with paths (`--dry-run` does not list them). The `--reporter json` report includes `check.changed` / `check.files` / `check.lockfile`.

### Up-to-date runs and `kubb-lock.json`

If nothing it reads has changed since the previous run, the build is skipped, `kubb-lock.json is up to date, generation is skipped` is printed (`✓ kubb generate · up to date` in plain output), and it exits with `0`. The run is up to date when all of the following match `kubb-lock.json`: the config (including function sources), the spec and the local files referenced by `$ref`, the `dependencies` / `devDependencies` of each `package.json` from `root` up to the workspace root together with the Kubb version, and all generated files on disk. It always generates when the input is a URL / git, when `--watch` / `--check` / `--dry-run` or a reporter other than `cli` is specified, or when `output.postGenerate` or a storage other than `fs` is used. Changes to helper modules that the config imports or to formatter / linter config files are not detected, so use `--force` after editing them.

Every run that writes files makes `kubb generate` write `kubb-lock.json` to `root` (one entry per generated file). Commit it together with the generated files. Do not edit it by hand; after a merge conflict, run `kubb generate` and commit again. `--check` / `--dry-run` read it too.

```json
{
  "lockfileVersion": 1,
  "inputs": {
    "src/gen": {
      "hash": "0c3bf1dc…",
      "sources": ["openapi.yaml"]
    }
  },
  "files": {
    "src/gen/types/Pet.ts": {
      "source": "647596c2…",
      "output": "002220b7…"
    }
  }
}
```

With `--no-lockfile`, `kubb-lock.json` is neither read nor written, and it generates, formats, and lints every time. Formatted files are rewritten every time, and `--check --no-lockfile` usually exits with `1` when `output.format` or similar is set.

## Reporters

Reporters decide how the results of a run are output. Four are registered by default in the config `reporters`, and `--reporter` selects them by name (`--reporter cli,file`).

| Reporter | Output |
| --- | --- |
| `cli` | A summary at the end of the run in an interactive terminal; plain output in CI, pipes, or when run by an AI agent |
| `json` | Writes a machine-readable report to stdout, with run logs on stderr. For the JSON shape, see Machine-readable output in Diagnostics |
| `file` | Writes the summary, plugin timings, and problems to `.kubb/kubb[-<name>]-<timestamp>.log`. `<name>` is the config `name` (only when set) |
| `html` | Writes a report for browsing the generated files and diagnostics to `.kubb/kubb[-<name>]-<timestamp>/index.html` |

```shell
kubb generate --reporter file       # write a log file
kubb generate --reporter json       # print a JSON report for CI
kubb generate --reporter cli,html   # run two reporters
```

### Plain output

The `cli` reporter prints plain text (no banner, spinner, colors, step lines, or update notice) in CI, pipes, and runs by AI coding agents such as Claude Code / Cursor / Codex. It shows up to 50 changed files and up to 20 problems (errors first), and only counts for the rest. Output on failure:

```text
✗ kubb generate failed · 1 error · 19ms
output: ./src/gen
versions: kubb 5.31.0, @kubb/plugin-ts 5.31.0, @kubb/plugin-zod 5.31.0

error KUBB_REF_NOT_FOUND: Could not find a definition for #/components/schemas/Pet.
  at: openapi.yaml:14:15 (#/components/schemas/Pet)
  why: A `$ref` could not be resolved in the source document.
  fix: Add the schema under `components.schemas`, or fix the `$ref`. Run `kubb validate` to check the spec.
  docs: https://kubb.dev/docs/5.x/reference/diagnostics#kubb-ref-not-found

next: fix the errors above, then run `kubb generate` again
```

On success, a `✓ kubb generate · 3 files changed · +11 -7 · 412ms` line follows, with per-file lines such as `modified  src/gen/types/Pet.ts  +8 -5`. AI agents are detected through environment variables such as `AI_AGENT` / `CLAUDECODE` / `CURSOR_AGENT` / `CODEX_SANDBOX`, and the output is plain even in a terminal (for live output, use `env -u CLAUDECODE kubb generate`). Use `--reporter json` for the JSON report.

The summary in an interactive terminal ends with a `Finished in` line (duration, output path, number of plugins).

```text
✓ Generated 18 files · 54 unchanged (12 via kubb-lock.json)
  14 added · 3 modified · 1 deleted · +312 −47
  Finished in 466ms · ./src/gen · 4 plugins
```

With `--dry-run`, the summary verdict starts with `◇ Dry run:` and ends with “Nothing was written.”.

### Exit codes

| Code | Without `--check` | With `--check` |
| --- | --- | --- |
| `0` | Success | Files on disk are up to date |
| `1` | Failed to load a config, or generation failed for any config | Files would be added, changed, or deleted |
| `2` | Invalid flag or argument (unknown flag, etc.) | Config load failure, generation failure, or invalid flag / argument |

One config failing does not stop the others. Ctrl+C exits with `130` and `SIGTERM` with `143` (the same in watch mode).

## Notes

- Source: https://kubb.dev/docs/5.x/reference/commands/generate (kubb@5.40.0, docs/5.x/reference/commands/generate.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `--check` (5.26.0, #4787), `kubb-lock.json`, up-to-date skipping, and `--force` (5.27.0, #4791), and `--no-lockfile` (5.27.0, #4802) were added. Terminal output changed to "details → one-line summary → `Finished in`" (5.28.0, #4811). Plain output and the `files` / `versions` of the JSON report for AI agent runs (5.32.0, #4895), and plain output in CI / pipes (5.33.0, #4904). Invalid flags, arguments, and environment variables exit with code 2 (5.33.0, #4905). `adapterOas` validates the spec only when `validate: true` (5.29.3, #4856).
- Migration (5.20 → 5.40): The camelCase flags (`--logLevel` / `--dryRun`) were removed in 5.34.0 (#4921). Use the kebab-case forms (`--log-level` / `--dry-run`).
- Not confirmed officially / measured: the 5.26.0 changelog (#4787) lists `--diff` alongside `--check`, but the 5.40.0 docs `generate` page has no `--diff`, and `args` in `packages/cli/src/commands/generate.ts` has no `diff` either (do not write anything that uses `--diff`).
- A `kubb-lock.json` with a different `lockfileVersion` is ignored.

## Related

- [validate](./validate.md)
- [init](./init.md)
