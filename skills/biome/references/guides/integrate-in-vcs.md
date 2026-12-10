# Integrate in VCS

Source: https://biomejs.dev/configuration/integrate-with-vcs

## VCS 統合設定

VCS 統合は、ignore ファイルの読み込みや変更ファイルの検出など VCS にしかできない追加機能を Biome に与える。サポートするのは Git のみで、オプトイン。この設定だけでは何も変わらず、使う機能を個別に有効化する。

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

CLI 専用。デフォルトブランチ（`vcs.defaultBranch`）と現在のリビジョンの間で変更されたファイルのみを処理する。`vcs.defaultBranch` の設定が必要（`--since` を渡す場合は不要）。コミット済みの変更だけを比較し、staged / unstaged の変更は含まないため CI 向け。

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

`--changed` はコードの実際の変更内容を見ず、空白や改行の追加だけでもファイルは「変更あり」になる。フォーマッタと linter の両方に適用され、差分のあるファイルのみを処理し、それを import する下流のファイルは検査しない（export された型を変えた場合は全体の lint が必要なことがある）。

### `--since=<branch>` フラグ

比較先を別のブランチにする。`vcs.defaultBranch` より優先される。`--changed` と併用する（`--since` は `--changed` を要求する。2.6.10 の `biome check --help` で確認）。

```bash
biome check --changed --since=develop
```

### `--staged` フラグ

ステージ済み（`git add` 済み）のファイルのみを処理する。コミット前のローカル確認用で、pre-commit フックでの使用に適している。`--write` を付けるとフォーマット・lint・import 整理・安全な修正を適用する。

```bash
biome check --staged
biome check --write --staged
```

注意: `--staged` は `ci` コマンドでは使用できない（CI ではふつうコミットしない）。

## Git フックでの実行

Lefthook / Husky + lint-staged / git-format-staged / pre-commit / 自作スクリプトの設定は `recipes/git-hooks.md`（公式は 2.6 で本ページ「Run Biome in Git hooks」に統合）。

## Notes

- 公式の `/guides/integrate-in-vcs` は `/configuration/integrate-with-vcs` へ移動した。`/recipes/git-hooks` は同ページの「Run Biome in Git hooks」に統合された（スキルの `recipes/git-hooks.md` は旧名のまま維持）
- Source: https://biomejs.dev/configuration/integrate-with-vcs/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
