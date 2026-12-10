# Git Hooks

Git フックで、コミット・push の前にステージ済みファイルを format / lint する。公式は 2.6 でこの内容を `/configuration/integrate-with-vcs#run-biome-in-git-hooks` に統合した（ファイル名は旧名のまま）。VCS 統合の設定は `guides/integrate-in-vcs.md`。

## Signature / Usage

多くの例で次の 2 フラグを併用する:

- `--files-ignore-unknown=true`: Biome が対応しないファイルを飛ばす（今後対応する種類も含めフックが扱える）
- `--no-errors-on-unmatched`: 処理対象が 0 件でもエラーにしない（Biome が無視するファイルだけをステージした場合など）

シェルスクリプトはプラットフォーム差があるため、Lefthook や pre-commit など専用ツールのほうが確実。

### 自作フック

`.git/hooks/pre-commit`（コミット前にステージ済みファイルを検査）:

```shell
#!/bin/sh
set -eu

npx @biomejs/biome check --staged --files-ignore-unknown=true --no-errors-on-unmatched
```

安全な修正も適用してステージする場合（ステージ済みファイルに未ステージの変更があると `git update-index --again` が一緒にステージしてしまうため、その場合は失敗させる）:

Adapted (not in the official docs): the official hook checks `'^MM'`, which misses staged-then-edited added or renamed files (`AM`, `RM`); the pattern is widened to any staged status with a worktree change.

```shell
#!/bin/sh
set -eu

if git status --short | grep --quiet '^[MARC][MD]'; then
  printf '%s\n' "ERROR: Some staged files have unstaged changes" >&2
  exit 1;
fi

npx @biomejs/biome check --write --staged --files-ignore-unknown=true --no-errors-on-unmatched

git update-index --again
```

### Lefthook

高速・クロスプラットフォーム・依存関係なし。Lefthook をインストールし、リポジトリルートに `lefthook.yml` を作って `lefthook install` を実行する。コミット前の検査:

```yaml
pre-commit:
  commands:
    check:
      run: npx @biomejs/biome check --no-errors-on-unmatched --files-ignore-unknown=true {staged_files}
```

format・lint・安全な修正まで行うには `--write` を付け、`stage_fixed: true` で修正済みファイルをステージに戻す:

```yaml
pre-commit:
  commands:
    check:
      run: npx @biomejs/biome check --write --no-errors-on-unmatched --files-ignore-unknown=true {staged_files}
      stage_fixed: true
```

push 前に検査する場合は `pre-push` と `{push_files}`:

```yaml
pre-push:
  commands:
    check:
      run: npx @biomejs/biome check --no-errors-on-unmatched --files-ignore-unknown=true {push_files}
```

一部のファイルだけ処理するには `glob: "*.{js,ts,jsx,tsx}"` 等を足す（その場合 `--files-ignore-unknown=true` は不要）。

### Husky

Husky は未ステージの変更を隠さず、ステージ済みファイルの一覧も提供しないため、`lint-staged` か `git-format-staged` と組み合わせることが多い。`package.json` があれば `scripts.prepare` でインストールのたびにセットアップできる:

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

`package.json`（Biome が対応する全ステージ済みファイルを format・lint・import 整理・安全な修正）:

```json
{
  "lint-staged": {
    "*": [
      "biome check --write --no-errors-on-unmatched --files-ignore-unknown=true"
    ]
  }
}
```

lint-staged は配列の全コマンドを実行する（選択肢ではなく手順の追加）。挙動は引数で調整する:

- `--write` を外すと報告のみ（ファイルは変更しない）
- `--unsafe` を足すと unsafe な修正も適用
- `--assist-enabled=false` で import 整理等の assist を除外
- `biome format --write` は format のみ、`biome lint --write` は lint と安全な修正のみ
- `"*"` を `"*.{js,ts,cjs,mjs,d.cts,d.mts,jsx,tsx,json,jsonc,css}"` 等に変えれば対象を絞れる（`--files-ignore-unknown=true` は不要になる）

全コマンドに `--no-errors-on-unmatched` を残す。

#### git-format-staged

Lefthook / pre-commit / lint-staged と違い内部で `git stash` を使わないため、未ステージの変更が衝突しても手動介入が要らない。`.husky/pre-commit`（検査のみ）:

```shell
git-format-staged --formatter 'biome check --files-ignore-unknown=true --no-errors-on-unmatched --stdin-file-path="{}"' '*'
```

format・lint・安全な修正まで行う場合:

```shell
git-format-staged --formatter 'biome check --write --files-ignore-unknown=true --no-errors-on-unmatched --stdin-file-path="{}"' '*'
```

### pre-commit フレームワーク

任意の言語のプロジェクトで使えるフック管理ツール。`biomejs/pre-commit` リポジトリが 4 つのフックを提供する:

| Hook ID | 内容 |
| --- | --- |
| `biome-ci` | format・import 整理・lint ルールを検査する |
| `biome-check` | コミット対象を format・import 整理・lint・安全な修正する |
| `biome-format` | コミット対象を format する |
| `biome-lint` | コミット対象を lint し安全な修正を適用する |

pre-commit をインストールし、プロジェクトルートに `.pre-commit-config.yaml` を作り、`pre-commit install` を実行する。`git commit` のたびに `biome check --write` を実行する `biome-check` の設定例:

```yaml
repos:
  - repo: https://github.com/biomejs/pre-commit
    rev: "v2.6.10"
    hooks:
      - id: biome-check
```

リポジトリの各タグは同じ番号の Biome 版をインストールする。最新へは `pre-commit autoupdate`。npm パッケージとして Biome を入れているプロジェクトでは `package.json` と `.pre-commit-config.yaml` の両方を更新する手間を避けるため、ローカルフックを使う:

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

`files` は任意（`--files-ignore-unknown=true` が未対応ファイルを飛ばす）。

## Notes

- Adapted from the official docs: the official hook detects unstaged changes with `grep --quiet '^MM'`, which does not match `AM` / `RM` (added or renamed, then edited). The example uses `'^[MARC][MD]'` so that `git update-index --again` never stages unrelated edits.
- Lefthook `v2.1.6` より古い版で端末に生の ANSI エスケープが出る場合は、Lefthook のアップグレード・色設定、`NO_COLOR` の設定、または Biome に `--colors=off` を渡す
- `rev: "v2.6.10"` の GitHub タグ（`biomejs/pre-commit`）の実在を確認済み。旧版の例にあった `additional_dependencies` は 2.6 の公式ページでは使わない
- Source: https://biomejs.dev/configuration/integrate-with-vcs/#run-biome-in-git-hooks (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)

## Related

- [Integrate in VCS](../guides/integrate-in-vcs.md)
