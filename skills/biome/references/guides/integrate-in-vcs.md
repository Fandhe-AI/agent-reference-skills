# Integrate in VCS

Source: https://biomejs.dev/configuration/integrate-with-vcs

## VCS 統合設定

VCS integration gives Biome additional capabilities that only a VCS can provide, such as reading ignore files and detecting changed files. Only Git is supported, and it is opt-in. This setting alone changes nothing; enable the features you use individually.

```json
{
  "vcs": {
    "enabled": true,
    "clientKind": "git"
  }
}
```

## .gitignore の尊重

`vcs.useIgnoreFile` を有効にすると、`.gitignore` と `.ignore` に記載されたファイルを処理対象から除外する。Git リポジトリでは Git のローカル除外ファイル `.git/info/exclude` も同様に適用する（2.5.0。linked worktree では共通の Git ディレクトリの `.git/info/exclude` を読む）。

```json
{
  "vcs": {
    "enabled": true,
    "clientKind": "git",
    "useIgnoreFile": true
  }
}
```

## 変更ファイルのみ処理

### `--changed` フラグ

CLI only. Processes only the files changed between the default branch (`vcs.defaultBranch`) and the current revision. Requires `vcs.defaultBranch` to be set (not needed if you pass `--since`). It compares committed changes only and does not include staged / unstaged changes, so it is intended for CI.

```json
{
  "vcs": {
    "enabled": true,
    "clientKind": "git",
    "defaultBranch": "main"
  }
}
```

```bash
biome check --changed
```

`--changed` does not look at the actual content of the changes, so even adding only whitespace or newlines marks a file as "changed". It applies to both the formatter and the linter, processes only files with differences, and does not check downstream files that import them (if you change an exported type, you may need to lint everything).

### `--since=<branch>` フラグ

Compares against a different branch. Takes precedence over `vcs.defaultBranch`. Use together with `--changed` (`--since` requires `--changed`; confirmed with `biome check --help` in 2.6.10).

```bash
biome check --changed --since=develop
```

### `--staged` フラグ

Processes only staged files (those added with `git add`). Intended for local checks before committing and suitable for use in a pre-commit hook. With `--write`, it applies formatting, lint, import organization, and safe fixes.

```bash
biome check --staged
biome check --write --staged
```

Note: `--staged` cannot be used with the `ci` command (CI usually does not commit).

## Running in Git hooks

For Lefthook / Husky + lint-staged / git-format-staged / pre-commit / custom script setups, see `recipes/git-hooks.md` (the official docs merged it into this page's "Run Biome in Git hooks" in 2.6).

## Notes

- The official `/guides/integrate-in-vcs` moved to `/configuration/integrate-with-vcs`. `/recipes/git-hooks` was merged into the "Run Biome in Git hooks" section of the same page (the skill's `recipes/git-hooks.md` keeps the old name)
- Source: https://biomejs.dev/configuration/integrate-with-vcs/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
