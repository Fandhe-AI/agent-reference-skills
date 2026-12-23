# turbo trace

## Signature / Usage

Experimental command that selects the test files a change can affect. It follows the imports and other references of each test file through the repository, and reports a test when a changed file is in its trace.

```bash
TURBO_EXPERIMENTAL_TRACE=1 turbo trace affected
```

```bash
turbo trace affected [flags]
```

```bash
turbo trace why packages/app/test/total.test.js packages/math/src/add.js
```

```bash
turbo trace why --summary --changed docs/guide.md
```

```bash
turbo trace lint
```

## Options / Props

### turbo trace affected

Lists the test files that the changes between two git refs, or the given files, can affect. With no flags, the changes are those from the merge base with `main` to the working tree, including uncommitted and untracked files. Output is one test path per line, relative to the repository root.

| Flag | Default | Description |
|---|---|---|
| `--base <ref>` | `TURBO_SCM_BASE`, else merge base with `main` | Base git ref |
| `--head <ref>` | `TURBO_SCM_HEAD`, else working tree | Head git ref. References between files are always read from the working tree; if `--head` is not the checked-out commit, files differing between it and the working tree also count as changes |
| `--changed <file...>` | — | Use these files (relative to the current directory) as the changes instead of git; an existing file counts as modified, a missing one as deleted. Cannot be combined with `--base` or `--head` |
| `--filter <selector>` / `-F` | — | Show only tests of matching packages. Narrows output only; selection always considers the whole repository |
| `--tests <framework...>` | `all` | `jest` / `vitest` / `gotest` / `cargo-test` / `all`; any other value is an error. Tasks that start a framework not asked for are listed as uncovered |
| `--strict` | — | Make no assumptions: every uncertainty selects the tests it may affect |
| `--explain <test...>` | — | Explain why each test file is or is not selected, instead of listing. Cannot be combined with `--json` or `--exit-code` |
| `--json` | — | Print the selection as JSON |
| `--for-runners` | — | One-line JSON for test runner plugins. Cannot be combined with `--json` or `--explain` |
| `--exit-code` | — | Exit `1` when a test is selected or a task must run whole, `0` when nothing must run, `2` on errors |
| `--cache-dir <path>` | — | Filesystem cache directory the graph is fetched from and, in CI, put into, as `turbo run --cache-dir` |
| `--cache <options>` | — | Read and write the graph in local and remote caches as `turbo run --cache`; e.g. `--cache=local:r,remote:r` never puts a graph |

```bash
turbo trace affected --changed packages/math/src/add.js
```

```bash
turbo trace affected --exit-code
```

`--json` output (each list has the same shape as `affectedTasks` of `turbo query affected`; items are sorted by path):

```json
{
  "affectedTests": {
    "items": [
      {
        "path": "packages/app/test/total.test.js",
        "package": "app",
        "task": "app#test",
        "reason": {
          "__typename": "FileChanged",
          "filePath": "packages/math/src/add.js"
        }
      }
    ],
    "length": 1
  },
  "uncoveredTasks": {
    "items": [],
    "length": 0
  }
}
```

Each item has `path`, `package` (`//` for the root), `task` (`<package>#<script>`, or `null` when none is known), and `reason`:

| `reason.__typename` | Meaning | Fields |
|---|---|---|
| `TestChanged` | The test file itself changed | |
| `FileChanged` | A changed file is reached through imports | `filePath` |
| `PackageDependencyChanged` | A third-party package that the test uses resolves differently | `packageName` |
| `NameReferenced` | A string in loaded code names a changed path | `filePath` |
| `TaskChanged` | A CI job, script or service that runs the test changed | `filePath` |
| `Uncertain` | The test reaches code that cannot be analyzed statically, so any change selects it | `filePath` |
| `NotInGraph` | A test file that is not a traced source file | |
| `UnknownTest` | A file that looks like a test in a package whose list of tests cannot be told: always selected | |
| `AllTestsChanged` | Every test is selected: the changes could not be read, or a file that steers the selection changed | `description` |

`uncoveredTasks` lists tasks that start tests the command cannot map to files (e.g. mocha, `node --test`); each must run whole and has `task`, `package`, and `description`. Without `--json` they are printed to stderr.

`--for-runners` (a plugin reads the file named by the `TURBO_TRACE_SELECTION` environment variable and drops test files the change cannot affect):

```bash
turbo trace affected --for-runners > selection.json
```

```json
{
  "version": 1,
  "runAll": false,
  "runWhole": ["packages/legacy/"],
  "files": ["packages/app/test/total.test.js"],
  "unselected": ["packages/app/test/greet.test.js"],
  "total": 2
}
```

- `version`: a plugin that reads another version runs every test.
- `runAll`: `true` when every test must run; `files` then lists every test.
- `runWhole`: directories (ending in `/`) of the packages of `uncoveredTasks`; every test below them runs. An uncovered root-package task gives an empty string, so every test runs.
- `files` / `unselected`: selected test files, and known test files not selected. A plugin drops a file only when it is in `unselected` and below no `runWhole` directory; a file in neither list runs (including tests left out by `--filter` and `--tests`).
- `total`: `files` plus `unselected`.

### turbo trace why

`turbo trace why <test> [file]` explains why a change selects a test: what changed, the code that makes the change matter, the kind of link, and each step to the test. Paths are relative to the current directory. With a `file`, that file is the change; without one, the changes are those of `turbo trace affected`, with the same `--base`, `--head`, `--changed` (and `--tests`, `--strict`) flags:

```bash
turbo trace why packages/app/test/total.test.js --base main
```

| Flag | Default | Description |
|---|---|---|
| `--summary` | — | Instead of one test, rank the constructs that select the tests of the change |
| `--top <n>` | `20` | With `--summary`: number of constructs to list; `0` lists all |
| `--json` | — | Print the explanation as JSON |

Exit code is `0` when the change selects the test and `1` when it does not (it then prints `not selected by this change`). The first line gives the reason as `affected --json` reports it; each numbered block is a witness, one way the change reaches the test:

```txt
apps/web/test/cart.test.ts: selected by the change to packages/math/src/add.ts (modified) (FileChanged packages/math/src/add.ts)
  1. import: modified
        packages/math/src/add.ts
     -> packages/math/src/index.ts  (re_export "./add" at packages/math/src/index.ts:1)
     -> apps/web/test/cart.test.ts  (import "@acme/math" at apps/web/test/cart.test.ts:2)
  no other kind of link selects it (one witness per kind is known: the same kind may hold more constructs)
```

| Link | The change reaches the test because | Reason in `affected` |
|---|---|---|
| `import`, `asset` | A file imports or reads the changed file | `FileChanged` |
| `the test itself` | The test file changed | `TestChanged` |
| `name reference` | Code loaded together with a read of a computed path names the changed path (by a string or a file's location) | `NameReferenced` |
| `scope membership` | The changed path matches the pattern that bounds a read | `FileChanged` |
| `directory listing` | The changed path was added to or removed from a directory that the code lists | `FileChanged` |
| `task input` | The changed file is an input of a task whose output the test loads | `FileChanged` |
| `task definition` | A script, CI job or service that runs the test changed | `TaskChanged` |
| `bounded load` | A load with a computed target can reach a package that the change affects | `Uncertain` |
| `open load or read` | The test reaches code that cannot be analyzed; selected whatever changes | `Uncertain` |
| `package dependency` | A third-party package resolves differently | `PackageDependencyChanged` |

`why` knows one witness per kind of link, so the list of witnesses is a lower bound. A test that reaches code which cannot be analyzed (and an `UnknownTest`) is selected even with no change; the witness is marked `(needs no change)`.

In `--summary` output, `tests` counts selected tests whose first witness is the construct and `also` counts those another kind of link selects too. Without a change (`--base HEAD` on a clean tree), it lists what selects tests whatever changes.

### turbo trace lint

Reports code that cannot be analyzed statically, and the assumptions the selection makes. Exits `1` when there are findings, `0` otherwise. `--json` prints the findings as JSON.

## Notes

- Experimental and hidden from `turbo --help`; flags, output, and storage may change in any release.
- The command runs only when `TURBO_EXPERIMENTAL_TRACE` is `1` or `true`. Without it, `turbo trace` means `turbo run trace` (a task named `trace`). The variable is read only from the environment and does not change `turbo run`.
- Unrelated to the global `--trace <FILE>` flag, which saves a performance trace of any `turbo` command.
- The standalone command is not supported on Windows yet (it exits with an error).
- No configuration file; `lint` reads no baseline file. The trace reads `turbo.json` / `turbo.jsonc` at the repository root; with another one (`--root-turbo-json`), `affected` selects every test and `why` / `lint` stop with an error.
- Static analysis only: it never runs tests or the build. If the changes cannot be read (the comparison needs everything between base and head in the checkout), every test is selected.
- Storage: the graph is in `.turbo/trace` (keep it in `.gitignore`); its caches are in the user cache directory (`~/.cache/turbo/trace` on Linux, `~/Library/Caches/turbo/trace` on macOS), so restoring `.turbo` into another checkout is safe. `cacheMaxAge` / `cacheMaxSize` also clean the graph directory; shards the graph needs are never evicted.
- Turborepo's cache: in CI, `turbo trace affected` puts the graph into the cache (local, Remote Caching, `--cache-dir`, `--cache`), keyed by commit SHA, `turbo` version, OS, and architecture. A checkout without a graph fetches that of `HEAD`, else the merge base with the base ref, else one of its 20 nearest first-parent ancestors. A machine outside CI fetches graphs and never puts one.
- In `turbo run`: for the inferred Cargo workspace `test` task, `turbo run` selects affected tests using nightly Cargo's unit graph. This also works on Windows and does not need `TURBO_EXPERIMENTAL_TRACE`; with stable Cargo or no compatible unit graph it runs the full workspace test command. Changes start at `TURBO_SCM_BASE`, else the GitHub Actions pull request or push base, else the merge base with `main`, and end at `TURBO_SCM_HEAD`, else the working tree; they are unknown in a shallow clone without the base or outside git.
  - Affected crates run with `--exclude` for the others (plus `--test <name>` when only integration tests are affected and no selected crate needs other targets); if no test is affected the task has no command; if there are no changes or they are unknown, every test runs. These arguments are part of the task hash and appear in `--dry`.
  - A task with a `command` in `turbo.json` runs as written.
  - Not yet: individual test filters, single-crate `test` tasks (`--filter=<crate>`) and other test runners, fetching the graph from the cache, partial results (if selection fails, every test runs).
- Source: https://turborepo.dev/docs/reference/trace (vercel/turborepo tag v2.11.17, fetched 2026-12-23).

## Related

- [turbo query](./query.md)
- [turbo run](./run.md)
- [System Environment Variables](../configuration/system-environment-variables.md)
- [Rust (experimental support)](../guides-tools/rust-experimental.md)
