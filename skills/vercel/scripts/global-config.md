# Global Config

Global Config（旧 Edge Config）ストアの作成・アイテム管理・トークン・バックアップ

> **注記**: `vercel edge-config` エイリアスは現行の公式ページでは未確認。`add` / `get` は互換エイリアスとして動作するが非推奨警告が出る（新規には `create` / `inspect` を使う）。

## ストアの一覧表示

デフォルトサブコマンド（`vercel global-config` のみでも同じ）。

```sh
vercel global-config list
```

## ストアの作成

スラッグと初期アイテム（任意）を指定して作成。

```sh
vercel global-config create flags --items '{"betaUiEnabled":true,"region":"sfo1"}'
```

## ストアの詳細確認

ID またはスラッグで指定。

```sh
vercel global-config inspect flags
```

## ストアの更新

スラッグの変更。

```sh
vercel global-config update flags --slug feature-flags
```

アイテムをバッチでパッチ（`operation` は `create` / `update` / `upsert` / `delete`）。

```sh
vercel global-config update flags --patch '{"items":[{"operation":"upsert","key":"betaUiEnabled","value":true}]}'
```

## ストアの削除

> **警告**: ストアを削除するとアイテムも含めて完全に削除される。

```sh
vercel global-config delete flags --yes
```

vercel@68.7.0 のリリースノート: `delete` は `--yes` に代えて承認 `--confirm-name`（ストアの slug、slug が 1 語でなければストア ID）を取る。端末では y/N でなく slug の入力が必要。エージェントは `--yes` では削除できず、承認なしでは `confirmation_required`（exit 2）になり、`--effects-digest` も渡す。人とスクリプトでは `--yes` が次のメジャーまで警告付きで動く。公式ページは `--yes` のまま。

## アイテムの参照

全アイテムを一覧表示。

```sh
vercel global-config items flags
```

キー指定で単一アイテムを取得。

```sh
vercel global-config items flags --key betaUiEnabled
```

## 読み取りトークンの管理

トークンの一覧表示。

```sh
vercel global-config tokens flags
```

トークンの発行。

```sh
vercel global-config tokens flags --add "Production read"
```

トークンの失効。

> **警告**: 失効させたトークンはランタイムからの読み取りに使用できなくなる。

```sh
vercel global-config tokens flags --remove tok_abc123 --yes
```

vercel@68.7.0 のリリースノート: `tokens --remove` も `--yes` に代えて `--confirm-name`（失効させる各トークン ID）を取る。`--yes` は次のメジャーまで警告付きで動く。公式ページは `--yes` のまま。

## バックアップの管理

バックアップ一覧の表示。

```sh
vercel global-config backups flags
```

特定バージョンのバックアップを確認。

```sh
vercel global-config backups flags --backup-version backup_version_abc123
```

バックアップから復元。

> **警告**: 復元は本番の Global Config アイテムを即座に上書きする。

```sh
vercel global-config backups flags --restore backup_version_abc123 --yes
```

## スナップショットの書き出し

環境変数で接続した Global Config のスナップショットを `.vercel/output/snapshots/global-config`（または `--output`）に書き出す（vercel@68.1.0 のリリースノート。公式ページ未掲載）。`VERCEL_EMBED_GLOBAL_CONFIGS_IN_ZIP=1` のとき `vercel build` が同じ場所へ書き出す。

```sh
vercel global-config prepare
```
