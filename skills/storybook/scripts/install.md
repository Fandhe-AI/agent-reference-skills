# Install

Storybook のインストールとプロジェクトへの初期設定。

## 新規プロジェクトへのインストール（推奨）

```sh
npm create storybook@latest
```

```sh
pnpm --allow-build=esbuild create storybook@latest
```

```sh
yarn create storybook@latest
```

pnpm 10 以降は esbuild の postinstall が既定でブロックされるため `--allow-build=esbuild` を付ける（pnpm 10.2 以降）。Storybook 11 の公式スニペットは `@next` タグ（`npm create storybook@next`）を示しているが、2026-12-23 時点の `next` はプレリリース（11.2.0-alpha.1）を指す。正式版は `@latest`。

JavaScript プロジェクトでは init が `main.mjs` を作る。

`create storybook` は Storybook 8.3 以降の推奨インストール方法。

## バージョンを指定してインストール

```sh
npm create storybook@8.3
```

## 既存プロジェクトへの init（8.2 以前）

```sh
npx storybook@8.2 init
```

## 特定フィーチャーを指定してインストール

```sh
npm create storybook@latest --features docs test a11y
```

利用可能な値: `docs`, `test`, `a11y`, `ai`（スペース区切り。`ai` はエージェントスキルと、React / Vue / Angular の Vite プロジェクトでのセットアップ用プロンプト）。

## TypeScript の自動追加を制御

```sh
npm create storybook@latest --install-typescript
```

プロジェクトに `typescript` が無いとき、React は `typescript@^7.1`、他の renderer は `typescript@^6` を devDependencies に確認なしで追加する。TypeScript 7.0 の React プロジェクトは `typescript@^7.1` へ上げる（`--no-install-typescript` で追加も確認もしない）。

## AI エージェントモードの強制 / 無効化

```sh
npm create storybook@latest --agent
```

`--agent` はプロンプトをスキップし（`--yes` 相当）、デバッグログを書き、dev サーバーを起動しない。`--no-agent` でエージェント検出時も無効化できる。

## パッケージマネージャーを指定してインストール

```sh
npm create storybook@latest --package-manager=npm
```

`npm`, `yarn`, `pnpm` を指定可能。

## フレームワーク型を指定してインストール

```sh
npm create storybook@latest --type solid
```

## インタラクティブプロンプトをスキップ

```sh
npx storybook@latest init --yes
```

## dev サーバーを起動せずに初期化のみ実行

```sh
npx storybook@latest init --no-dev
```

## インストール後に開発サーバーを起動

```sh
npm run storybook
```
