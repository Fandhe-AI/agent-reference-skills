# Validate

editorconfig-checker を使ったファイルの検証（.editorconfig ルールへの準拠確認）。

## Signature / Usage

### プロジェクト全体の検証（git 管理ファイルが対象）

```sh
editorconfig-checker
```

git リポジトリルートで実行すると、git に追加されたテキストファイルが対象。通常のディレクトリでは全テキストファイルが対象。

### 特定ファイルの検証

```sh
editorconfig-checker FILE1 FILE2
```

### 複数パターンを除外して検証

```sh
editorconfig-checker --exclude "node_modules|myBinary"
```

### 正規表現で除外パターンを指定して検証

```sh
editorconfig-checker -exclude "\.md$"
```

### デフォルト除外パターンを無視して検証

```sh
editorconfig-checker --ignore-defaults
```

### 検証対象ファイル一覧の表示（実際のチェックなし）

```sh
editorconfig-checker --dry-run
```

### カスタム設定ファイルを使って検証

```sh
editorconfig-checker -config .editorconfig-checker.json
```

### 詳細ログを出力して検証

```sh
editorconfig-checker -verbose
```

### 修正可能な違反を自動修正してから検証

```sh
editorconfig-checker -fix
```

### 文字コードチェックを無効にして検証

```sh
editorconfig-checker -disable-charset
```

### indent_size チェックのみ無効にして検証

```sh
editorconfig-checker -disable-indent-size
```

### 最大行長チェックを無効にして検証

```sh
editorconfig-checker -disable-max-line-length
```

### 行末チェックを無効にして検証

```sh
editorconfig-checker -disable-end-of-line
```

### インデントチェックを無効にして検証

```sh
editorconfig-checker -disable-indentation
```

### 末尾空白チェックを無効にして検証

```sh
editorconfig-checker -disable-trim-trailing-whitespace
```

### 最終改行チェックを無効にして検証

```sh
editorconfig-checker -disable-insert-final-newline
```

### npm script として実行

```sh
npm run lint:editorconfig
```

`package.json` に以下を追加した場合に使用する。

```json
"scripts": {
  "lint:editorconfig": "editorconfig-checker"
}
```

### Docker で実行

Adapted (not in the official docs): the volume option is quoted.

```sh
docker run --rm --volume="$PWD:/check" ghcr.io/editorconfig-checker/editorconfig-checker:4.1.0
```

### バージョン表示（editorconfig-checker）

```sh
editorconfig-checker --version
```

### ヘルプ表示（editorconfig-checker）

```sh
editorconfig-checker --help
```

### GitHub Actions 形式で出力

```sh
editorconfig-checker -format github-actions
```

`-format` オプションの値: `default`, `codeclimate`, `gcc`, `github-actions`

## Notes

- Based on the editorconfig-checker v4.1.0 (`1cfc846`) README, release notes and source, fetched 2026-12-23.
- `-exclude` takes a single regular expression; combine patterns with `|` (`-exclude "vendor|testdata"`). Repeating `--exclude` is not shown in the README.
- `-f` and `-format` both select the output format (`default`, `codeclimate`, `gcc`, `github-actions`).
- The README gives the Docker image with the version tag `4.1.0`.
- Adapted: the README writes `--volume=$PWD:/check` without quotes, which a POSIX shell splits when the path contains spaces.
- `-fix` (written `--fix` in the README) fixes `trim_trailing_whitespace = true`, `end_of_line` and `insert_final_newline`. Since v4.1.0 it also adds or removes the BOM of UTF-8 files to match `charset` (`utf-8-bom` / `utf-8`), unless `-disable-charset` is given. The "Fixing files" section of the v4.1.0 README still says `charset` violations are check-only; the release notes ("honor charset when applying --fix", #647) and `internal/fix/fix.go` contradict it. Indentation, `indent_size` and `max_line_length` violations are check-only.
- `-fix` rewrites files in place; run it on a committed working tree so changes can be reviewed.
- `ec` is an alias provided by the npm wrapper (stated in its README); the v4.1.0 README of editorconfig-checker itself does not mention it.
- Source: https://github.com/editorconfig-checker/editorconfig-checker/blob/v4.1.0/README.md (fetched 2026-12-23)
- Source: https://github.com/editorconfig-checker/editorconfig-checker/releases/tag/v4.1.0 (fetched 2026-12-23)
- Source: https://github.com/editorconfig-checker/editorconfig-checker/blob/v4.1.0/internal/files/files.go (fetched 2026-12-23)
- Source: https://github.com/editorconfig-checker/editorconfig-checker/blob/v4.1.0/internal/fix/fix.go (fetched 2026-12-23)
- Source: https://github.com/editorconfig-checker/editorconfig-checker/blob/v4.1.0/internal/validation/validation.go (fetched 2026-12-23)
- Source: https://github.com/editorconfig-checker/editorconfig-checker.javascript/blob/683d5e588f1e77217a544fccac39593db320d02a/README.md (fetched 2026-12-23)
- Source: https://github.com/editorconfig/editorconfig/wiki/EditorConfig-Properties (fetched 2026-12-23)

### Changes in v4.1.0

- A file passed explicitly that matches an exclude pattern is now reported as `skipped: <path> (excluded by pattern <regex>)`; skipping alone leaves the exit status at 0. Excluded files inside a directory argument are not reported. `--ignore-defaults` checks files that only the default excludes would skip.
- A `max_line_length` value that is not a whole number (other than empty, `off` or `unset`) is now an error, once per file, with exit status 1. It used to turn the check off silently, so CI can start failing after the upgrade. `off` is accepted by the checker; the EditorConfig wiki lists `unset`.
- Property values are matched case-insensitively (`TRUE`, `LF`).
- With `end_of_line = cr`, each line is checked separately. In other files, a lone CR inside an LF line is no longer treated as a line break.
- Default excludes now come from `binary-extensions.json` (matched case-sensitively) plus the project rules, so more binary extensions are skipped; `.github/workflows/actions.lock` and `.ansible/` are excluded too.
- git-managed files with non-ASCII names are now checked.
- Content after a line longer than 64 KiB is now checked, and an unreadable file is reported as an error instead of panicking.
- The `github-actions` output format escapes file paths and messages.

## Related

- [install](./install.md) — Installing editorconfig-checker
- [generate](./generate.md) — Generating a configuration file
