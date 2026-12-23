# Upgrade

Storybook のバージョンアップグレードとマイグレーションコマンド。

## 最新バージョンへのアップグレード

```sh
storybook upgrade
```

Storybook 11 へは 10.x から上げる（10 未満は先に 10 へ）。公式の 11 向けコマンド: `npx storybook@next upgrade`（pnpm: `pnpm --allow-build=esbuild dlx storybook@next upgrade`、yarn: `yarn dlx storybook@next upgrade`）。10 へ上げる場合は `npx storybook@^10 upgrade`。2026-12-23 時点の `next` はプレリリース（11.2.0-alpha.1）を指すため、正式版 11 は `@latest` を使う。

## ドライランでアップグレード確認（変更を適用しない）

```sh
storybook upgrade --dry-run
```

## プロンプトをスキップして自動アップグレード

```sh
storybook upgrade --yes
```

> **警告**: `--yes` フラグはすべてのプロンプトをスキップして自動適用する。事前にドライランで内容を確認すること。フレームワーク移行や experimental feature flag など明示的な選択が必要な migration は実行されない。experimental feature flag を有効化する automigration は `--features` で事前選択できる（次節。Storybook 11.0 時点で対象の flag は無い）。フレームワーク移行は `--features` の対象外のため、`--yes` を付けずに対話プロンプトで選択するか `storybook automigrate` で実行する。

## experimental feature flag を有効化するオートマイグレーションを事前選択

```sh
storybook upgrade --features <flag>
```

experimental flag は opt-in で、自動では有効化されない。`--skip-automigrations` とは併用不可。Storybook 11.0 には、アップグレードが有効化を提案する experimental flag は無い（10.x の `experimentalReview` は削除済み、`experimentalDocgenServer` は `docgenServer` に改名され既定で有効）。

## autoblocker チェックをスキップして強制アップグレード

```sh
storybook upgrade --force
```

> **警告**: `--force` は autoblocker による保護チェックをスキップする。非互換性の問題が生じる可能性がある。

## 自動マイグレーションの確認（ドライラン）

```sh
storybook automigrate --dry-run
```

## 自動マイグレーションの実行

```sh
storybook automigrate
```

## プロンプトをスキップして自動マイグレーションを適用

```sh
storybook automigrate --yes
```

> **警告**: `--yes` フラグは確認なしで設定変更を適用する。バージョン管理下でのみ実行すること。

## 特定のオートマイグレーションを実行

```sh
npx storybook automigrate csf-factories
```

Storybook 11 で追加された automigration（`docgen-server` / `set-config-layout` / `story-sort-to-main` / `typescript-dependency` / `vitest-setup-file` など）も同じ形式で個別に再実行できる。モノレポで設定ディレクトリを指定するときは `--config-dir`（短縮 `-c`）。

```sh
npx storybook automigrate typescript-native-api
```

React / Svelte プロジェクトを TypeScript 7.0 から `typescript@^7.1` へ上げる。

```sh
npx storybook automigrate viewport-default-viewport
```

`parameters.viewport.defaultViewport` を preview の `initialGlobals` と story の `globals` へ移す。

## 利用可能なオートマイグレーション一覧の表示

```sh
storybook automigrate --list
```

## コードモッドの実行（手動マイグレーション）

```sh
npx storybook@latest migrate csf-2-to-3 --glob="**/*.stories.tsx"
```

CSF 2 から CSF 3 への変換（`--parser` は Storybook 11 の CLI から削除された。`--dry-run` は書き込まずに変更予定ファイル数を報告する）。

```sh
storybook migrate --list
```

利用可能なコードモッド一覧を表示する。

## 指定コードモッドのドライラン

```sh
storybook migrate <codemod-name> --dry-run
```

## 指定コードモッドを glob パターン対象ファイルに適用

```sh
storybook migrate <codemod-name> --glob "src/**/*.stories.tsx"
```
