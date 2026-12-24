# setup

設定ファイルと Git フックの初期設定。

## 設定ファイルの作成（Linux / macOS）

```sh
echo "export default { extends: ['@commitlint/config-conventional'] };" > commitlint.config.js
```

## 設定ファイルの作成（Windows）

```sh
node -e "fs.writeFileSync('commitlint.config.js', process.argv[1])" "export default { extends: ['@commitlint/config-conventional'] };"
```

## Husky の初期化（npm）

```sh
npx husky init
```

## Husky の初期化（yarn）

```sh
yarn husky init
```

## Husky の初期化（pnpm）

```sh
pnpm husky init
```

## Husky の初期化（bun）

```sh
bunx husky init
```

## commit-msg フックの設定（Linux / macOS）

Husky の初期化後に実行する。

Adapted (not in the official docs): the hook argument is wrapped in double quotes so that a path with spaces is not split.

```sh
echo "npx --no -- commitlint --edit \"\$1\"" > .husky/commit-msg
```

## commit-msg フックの設定（Windows）

Adapted (not in the official docs): the hook argument is wrapped in double quotes, written as `\x22` in the JavaScript string.

```sh
node -e "fs.writeFileSync('.husky/commit-msg', 'npx --no -- commitlint --edit \x22$'+'1\x22\n')"
```

## commit-msg フックの設定（npm スクリプト経由）

Adapted (not in the official docs): the hook argument is wrapped in double quotes so that a path with spaces is not split.

```sh
npm pkg set scripts.commitlint="commitlint --edit"
echo "npm run commitlint \"\${1}\"" > .husky/commit-msg
```

## npm スクリプトへの commit ショートカット追加

`@commitlint/prompt-cli` のインストールが前提（use-prompt ガイド）。`package.json` に以下を追加する。

```json
{
  "scripts": {
    "commit": "commit"
  }
}
```

## Notes

- Adapted in the commit-msg hook commands: docs/guides/local-setup.md (v21.3.0) leaves `$1` / `${1}` unquoted in the generated `commit-msg` file, which splits a path that contains spaces. The Windows command writes the quotes as `\x22`.
