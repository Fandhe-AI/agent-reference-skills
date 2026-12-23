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
vercel global-config delete flags --confirm-name flags --scope my-team
```

`--yes` は非推奨。承認は `--confirm-name`（ストアの slug、slug が 1 語でなければストア ID）で指定し、端末なしでは `--scope` も指定する。エージェントは人の承認後にのみ実行し、`--effects-digest` も渡す。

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
vercel global-config tokens flags --remove tok_abc123 --confirm-name tok_abc123
```

`--yes` は非推奨。`--confirm-name` には失効させる各トークン ID を指定する。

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

> **警告**: 復元は本番の Global Config アイテムを即座に置き換え、バックアップに無いアイテムは削除される。人の承認後に、プレビューが返した digest を `EFFECTS_DIGEST` に設定して実行する。

```sh
vercel global-config backups flags --restore backup_version_abc123 --confirm-name flags --effects-digest "$EFFECTS_DIGEST"
```

## スナップショットの書き出し

環境変数で接続した Global Config のスナップショットを `.vercel/output/snapshots/global-config`（または `--output`）に書き出す（vercel@68.1.0 のリリースノート。公式ページ未掲載）。`VERCEL_EMBED_GLOBAL_CONFIGS_IN_ZIP=1` のとき `vercel build` が同じ場所へ書き出す。

```sh
vercel global-config prepare
```

## Notes

- Source: https://vercel.com/docs/cli/global-config (last verified 2026-12-24)
