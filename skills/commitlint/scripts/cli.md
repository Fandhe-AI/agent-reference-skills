# cli

commitlint CLI コマンドの使い方。

## stdin からコミットメッセージを検証

```sh
echo "feat: add feature" | npx commitlint
```

## 最後のコミットを検証

```sh
npx commitlint --last --verbose
```

## v21 より前の 1 行形式で出力

```sh
npx commitlint --last --verbose --legacy-output
```

v21 で `input` の表示が新しい形式（入力を改行して表示）に変わった。`--legacy-output` は従来の 1 行形式（`input: ...`）で出力する。移行用のフラグで、将来のメジャーリリースで削除される予定（release-v21.0.0）。

## コミット範囲を指定して検証

```sh
npx commitlint --from HEAD~3 --to HEAD --verbose
```

`--from` に指定したコミットは範囲に含まれない（exclusive）。

## 最後のタグからのコミットを検証

```sh
npx commitlint --from-last-tag --to HEAD --verbose
```

## 設定ファイルを指定して実行

```sh
npx commitlint --config commitlint.config.js
```

指定したファイルが存在しない場合は `ENOENT` でリザルトコード 1 となる。rules が見つからない場合はリザルトコード 9 で終了する。

## 設定ファイルなしで組み込みデフォルト設定を使って検証

```sh
echo "feat: add new feature" | npx commitlint --default-config
```

rules が見つからない場合のみ、組み込みのデフォルト設定（@commitlint/config-conventional）にフォールバックする。rules を持つ設定ファイルが常に優先される。`--extends` で渡した設定はフォールバック適用時も保持され、デフォルト設定を上書きする。

## 共有設定を拡張して実行

```sh
npx commitlint --extends @commitlint/config-conventional
```

## Git フックから実行（commit-msg フック内での使用）

Adapted (not in the official docs): the hook argument is wrapped in double quotes so that a path with spaces is not split.

```sh
npx --no -- commitlint --edit "$1"
```

## 環境変数からファイルパスを取得して検証

```sh
npx commitlint --env COMMIT_MSG_FILE
```

## strict モードで実行

```sh
npx commitlint --strict --from HEAD~1 --to HEAD
```

strict モードでは warning がリザルトコード 2、error がリザルトコード 3 で終了する。

## 解決済み設定を JSON 形式で表示

```sh
npx commitlint --print-config json
```

`--print-config` の選択肢: `""` / `"text"` / `"json"`

## バージョン確認

```sh
npx commitlint --version
```

## ヘルプの表示

```sh
npx commitlint --help
```

## 追加の git log 引数を指定して検証

```sh
npx commitlint --from HEAD~5 --to HEAD --git-log-args "--first-parent"
```

## パスで絞り込んで検証

```sh
npx commitlint --from main --to HEAD --path packages/a
```

## Notes

- Adapted in the Git hook command: the argument is written as `"$1"` so that a commit message file path that contains spaces is passed as one argument.
