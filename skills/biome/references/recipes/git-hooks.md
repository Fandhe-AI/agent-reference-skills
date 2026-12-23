# Git Hooks

Use Git hooks to format / lint staged files before commit or push. The official docs merged this content into `/configuration/integrate-with-vcs#run-biome-in-git-hooks` in 2.6 (the file name keeps the old name). For VCS integration settings, see `guides/integrate-in-vcs.md`.

## Signature / Usage

Most examples use these two flags together:

- `--files-ignore-unknown=true`: skips files Biome does not support (the hook can also handle file types supported in the future)
- `--no-errors-on-unmatched`: does not error when there are no files to process (for example, when only files Biome ignores are staged)

Shell scripts differ across platforms, so dedicated tools such as Lefthook or pre-commit are more reliable.

### Custom hooks

`.git/hooks/pre-commit` (checks staged files before commit):

```shell
#!/bin/sh
set -eu

npx @biomejs/biome check --staged --files-ignore-unknown=true --no-errors-on-unmatched
```

To also apply safe fixes and stage them (if a staged file has unstaged changes, `git update-index --again` would stage them too, so the hook fails in that case):

Adapted (not in the official docs): the official hook checks `'^MM'`, which misses staged-then-edited added or renamed files (`AM`, `RM`); the pattern is widened to any staged status (including type changes, `T`) combined with any worktree change.

```shell
#!/bin/sh
set -eu

if git status --short | grep --quiet '^[^ ?!][^ ]'; then
  printf '%s\n' "ERROR: Some staged files have unstaged changes" >&2
  exit 1;
fi

npx @biomejs/biome check --write --staged --files-ignore-unknown=true --no-errors-on-unmatched

git update-index --again
```

### Lefthook

Fast, cross-platform, no dependencies. Install Lefthook, create `lefthook.yml` at the repository root, and run `lefthook install`. Pre-commit check:

```yaml
pre-commit:
  commands:
    check:
      run: npx @biomejs/biome check --no-errors-on-unmatched --files-ignore-unknown=true {staged_files}
```

To also format, lint, and apply safe fixes, add `--write` and use `stage_fixed: true` to re-stage the fixed files:

```yaml
pre-commit:
  commands:
    check:
      run: npx @biomejs/biome check --write --no-errors-on-unmatched --files-ignore-unknown=true {staged_files}
      stage_fixed: true
```

To check before push, use `pre-push` and `{push_files}`:

```yaml
pre-push:
  commands:
    check:
      run: npx @biomejs/biome check --no-errors-on-unmatched --files-ignore-unknown=true {push_files}
```

To process only some files, add `glob: "*.{js,ts,jsx,tsx}"` or similar (`--files-ignore-unknown=true` is then unnecessary).

### Husky

Husky neither hides unstaged changes nor provides a list of staged files, so it is often combined with `lint-staged` or `git-format-staged`. If there is a `package.json`, `scripts.prepare` can set it up on every install:

```json
{
  "scripts": {
    "prepare": "husky"
  }
}
```

#### lint-staged

`.husky/pre-commit`:

```shell
lint-staged
```

`package.json` (format, lint, organize imports, and apply safe fixes on all staged files Biome supports):

```json
{
  "lint-staged": {
    "*": [
      "biome check --write --no-errors-on-unmatched --files-ignore-unknown=true"
    ]
  }
}
```

lint-staged runs every command in the array (they are added steps, not alternatives). Adjust behavior with arguments:

- Removing `--write` only reports (files are not modified)
- Adding `--unsafe` also applies unsafe fixes
- `--assist-enabled=false` excludes assist actions such as import organizing
- `biome format --write` only formats; `biome lint --write` only lints and applies safe fixes
- Changing `"*"` to `"*.{js,ts,cjs,mjs,d.cts,d.mts,jsx,tsx,json,jsonc,css}"` or similar narrows the targets (`--files-ignore-unknown=true` becomes unnecessary)

Keep `--no-errors-on-unmatched` on every command.

#### git-format-staged

Unlike Lefthook / pre-commit / lint-staged, it does not use `git stash` internally, so conflicting unstaged changes need no manual intervention. `.husky/pre-commit` (check only):

```shell
git-format-staged --formatter 'biome check --files-ignore-unknown=true --no-errors-on-unmatched --stdin-file-path="{}"' '*'
```

To also format, lint, and apply safe fixes:

```shell
git-format-staged --formatter 'biome check --write --files-ignore-unknown=true --no-errors-on-unmatched --stdin-file-path="{}"' '*'
```

### pre-commit framework

A hook management tool usable in projects of any language. The `biomejs/pre-commit` repository provides four hooks:

| Hook ID | Description |
| --- | --- |
| `biome-ci` | Checks formatting, import organizing, and lint rules |
| `biome-check` | Formats, organizes imports, lints, and applies safe fixes to files being committed |
| `biome-format` | Formats files being committed |
| `biome-lint` | Lints files being committed and applies safe fixes |

Install pre-commit, create `.pre-commit-config.yaml` at the project root, and run `pre-commit install`. Example `biome-check` configuration that runs `biome check --write` on every `git commit`:

```yaml
repos:
  - repo: https://github.com/biomejs/pre-commit
    rev: "v2.6.12"
    hooks:
      - id: biome-check
```

Each repository tag installs the Biome version with the same number. To move to the latest, run `pre-commit autoupdate`. In projects that install Biome as an npm package, use a local hook to avoid updating both `package.json` and `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: local
    hooks:
      - id: local-biome-check
        name: biome check
        entry: npx @biomejs/biome check --write --files-ignore-unknown=true --no-errors-on-unmatched
        language: system
        types: [text]
        files: "\\.(jsx?|tsx?|c(js|ts)|m(js|ts)|d\\.(ts|cts|mts)|jsonc?|css)$"
```

`files` is optional (`--files-ignore-unknown=true` skips unsupported files).

## Notes

- Adapted from the official docs: the official hook detects unstaged changes with `grep --quiet '^MM'`, which does not match `AM` / `RM` (added or renamed, then edited). The example uses `'^[^ ?!][^ ]'` (first column: any staged status; second column: any worktree change, including `MT`) so that `git update-index --again` never stages unrelated edits.
- If raw ANSI escapes appear in the terminal with Lefthook older than `v2.1.6`, upgrade Lefthook, adjust its color settings, set `NO_COLOR`, or pass `--colors=off` to Biome
- Confirmed that the GitHub tag for `rev: "v2.6.12"` (`biomejs/pre-commit`) exists (checked 2026-12-23). `additional_dependencies`, used in the old example, is not used on the 2.6 official page
- Source: https://biomejs.dev/configuration/integrate-with-vcs/#run-biome-in-git-hooks (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)

## Related

- [Integrate in VCS](../guides/integrate-in-vcs.md)
