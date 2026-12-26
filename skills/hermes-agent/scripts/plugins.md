# Plugins

プラグインのインストール・管理・有効化・無効化。

## 対話式プラグイン切り替えUI

```bash
hermes plugins
```

一般プラグインの有効化・無効化と、Memory Provider / Context Engine の選択を 1 画面で行う。

## Plugin Catalog の検索

```bash
hermes plugins search [term]
hermes plugins search [term] --json
```

catalog は人手レビュー済みのプラグイン一覧。`term` を省略すると全件を表示する。6 時間キャッシュされ、オフライン時は同梱コピーを使う。catalog 掲載は審査済みを意味するが、コード監査済みではない。

## Plugin Catalog からのインストール

```bash
hermes plugins install <name>
```

catalog 名はレビュー済みの 40 桁 commit SHA に解決され、宣言された capability が表示される。例: Honcho は catalog 経由で `hermes plugins install honcho`。

## プラグインのインストール（Git URL または owner/repo）

```bash
hermes plugins install <git-url>
hermes plugins install <owner/repo>
hermes plugins install <identifier> --force
hermes plugins install <identifier> --ref <commit-sha>
```

生 URL は未レビューのカスタムソースとして扱われる。`--ref` は完全な SHA を pin する。

> **警告**: `--allow-removed` は catalog の削除済みリスト（ブロックリスト）を回避する危険なオプション。使用しない。

## インストール済みプラグインの更新

```bash
hermes plugins update <name>
hermes plugins update
hermes plugins update --yes
```

名前なしの `update` は更新可能なプラグインを一覧し、`Update all N? [Y/n]` を確認してから 1 つずつ更新する（1 件の失敗で残りは止まらず、失敗があれば終了コード 1）。端末が無い場合は `--yes` を付けない限り何も更新されない。`--yes` でも新しい capability は未許可のまま（fail-closed）。

## プラグインの削除

```bash
hermes plugins remove <name>
hermes plugins rm <name>
hermes plugins uninstall <name>
```

v1.1.1: プラグインがエージェントを別の場所で実行している間（そのマーカーがある間）、`remove` は拒否され、`disable` は対象エージェントと default エージェントで拒否される。先にプラグイン側でそのエージェントを off にする（`--force` はマーカーを残したまま実行する）。

> **警告**: 確認なしで、プラグインのディレクトリ（中に置いた自分のファイルや編集を含む）・設定項目・プラグインのサインイン情報を削除する。バックアップは作成されないため、必要なファイルは先に退避する。

## プラグインの有効化・無効化

```bash
hermes plugins enable <name>
hermes plugins disable <name>
```

インストールと有効化は別操作。

## インストール済みプラグインの一覧

```bash
hermes plugins list
hermes plugins ls
```

## プラグインの検証

```bash
hermes plugins doctor [path-or-id]
hermes plugins doctor [path-or-id] --ci
```

`--ci` はエラー時に終了コード 1 を返す。

## ツール設定の表示・対話式設定

```bash
hermes tools
hermes tools --summary
```

## メモリプロバイダーの設定

```bash
hermes memory setup
hermes memory status
hermes memory off
```

## Honcho メモリ統合の管理

```bash
hermes plugins install honcho
hermes memory setup
hermes honcho status
hermes honcho enable
hermes honcho disable
hermes honcho mode hybrid
```

Honcho は catalog plugin 化されており（v0.22.0〜）、`hermes plugins install honcho` 後、かつ `memory.provider` が honcho でアクティブな場合のみ `hermes honcho ...` が登録される。非アクティブなプロバイダーのサブコマンドは公開されない。従来の `hermes honcho setup` は `hermes memory setup` へリダイレクトされる。

## 公式プラグインの導入例（v0.23）

```bash
hermes plugins install agent-importers
hermes plugins install mcp-serve
```

`agent-importers` は `hermes import-agent` / `hermes claw` を、`mcp-serve` は `hermes mcp-serve` を提供する。

プラグインが提供する MCP サーバーはエージェントがチャットから変更できないため、プラグイン側で管理する。

## 注記

v1.0.0 の変更: `hermes plugins config <name>`（別名 `configure` / `settings`）は、プラグインが宣言した `config_schema` の各キー（`plugins.entries.<id>.settings` に保存）と `requires_env` の各変数（エージェントの `.env` に保存、秘密値はマスク入力）を対話式に編集する。`hermes plugins idle-tasks [name] [--pause TASK | --resume TASK]` はプラグインが `ctx.register_idle_task` で登録したアイドルタスクの一覧と一時停止・再開を行う。メモリプロバイダーの ByteRover / RetainDB は同梱ではなくなり、plugin catalog の非サポート Hermes Labs プラグインとして導入する。Teams 会議パイプラインは公式 `teams-pipeline` プラグイン（`hermes plugins install teams-pipeline --enable`）になった。

v0.23 の変更: `hermes plugins update`（名前なし）で更新可能なプラグインを一括更新できる。

- Source: https://hermesagent.com/docs/reference/cli-commands (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Source: https://hermesagent.com/docs/user-guide/import-from-other-agents (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
- Source: https://hermesagent.com/docs/user-guide/features/mcp (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
