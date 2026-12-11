# CLI

Storybook CLI の主要コマンド一覧。

## 開発サーバーの起動

```sh
storybook dev
```

## ポートを指定して起動

```sh
storybook dev --port 6006
```

## ホストを指定して起動

```sh
storybook dev --host 0.0.0.0
```

## ブラウザを開いて起動

```sh
storybook dev --open
```

Storybook 11 では `storybook dev` は既定でブラウザを開かず URL を表示する。`--no-open` は非推奨で、警告付きで無視される。

## CI モードで起動（プロンプトなし・ブラウザ非起動）

```sh
storybook dev --ci
```

## ドキュメントモードで起動

```sh
storybook dev --docs
```

## HTTPS で起動

```sh
storybook dev --https --ssl-cert ./cert.pem --ssl-key ./key.pem
```

## スモークテスト（起動確認後に終了）

```sh
storybook dev --smoke-test
```

## テレメトリを無効化して起動

```sh
storybook dev --disable-telemetry
```

## 環境情報の表示

```sh
storybook info
```

OS、Node.js、npm、インストール済み Storybook パッケージのバージョンを出力する。

## ヘルスチェックの実行

```sh
storybook doctor
```

プロジェクト内の一般的な問題を検出して修正提案を出力する。

## AI エージェント向けセットアップ指示の生成

```sh
storybook skills setup
```

Storybook 11 で `storybook ai setup` から改名された（experimental）。React / Angular / Vue renderer + Vite builder の構成のみ対応。Storybook の設定と初期ストーリー作成を指示する Markdown を stdout に出力する。

## 指示をファイルに出力

```sh
storybook skills setup > storybook-setup.md
```

シェルアクセスの無いエージェントへ渡すときはリダイレクトでファイルへ書き出す。

## エージェント向けスキル指示の表示

```sh
storybook skills --help
```

利用可能なスキル ID（`component-docs` / `write-stories` / `test-stories` / `ui-review` / `setup`）を一覧表示する。

## エージェント向けツールの実行

```sh
storybook tools docs list
```

コンポーネント一覧の取得、ストーリー検索、テスト実行、レビュー公開などのツール（experimental）。`--json` で構造化出力、`--help` でツールの引数を表示。

## ストーリーインデックスのビルド

```sh
storybook index
```

## ストーリーインデックスをファイルに出力

```sh
storybook index --output-file ./storybook-index.json
```

## ヘルプの表示

```sh
storybook --help
```
