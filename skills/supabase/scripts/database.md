# Database

データベースのマイグレーション・スキーマ管理・検査コマンド。

## マイグレーションファイルの新規作成

```sh
supabase migration new <name>
```

`supabase/migrations/<timestamp>_<name>.sql` を生成する。

## 未適用マイグレーションをローカルに適用

```sh
supabase migration up
```

## マイグレーション一覧の確認（ローカル vs リモート）

```sh
supabase migration list --remote
```

## マイグレーション履歴テーブルからマイグレーションファイルを取得

```sh
supabase migration fetch --remote
```

リモートのマイグレーション履歴テーブルからファイルを取得する。`--remote` を付けない場合の対象はローカル DB。

## マイグレーションのロールバック

> **警告**: 対象 DB の全データが失われる。ユーザースキーマをすべて drop し、`auth` のテーブル（ユーザーなど）も空にしてから、戻した先の version まで migration と seed を適用し直す。

対象はローカル DB が既定で、確認は出ない。`--remote` を付けるとリモートの DB が対象になるため、対象とバックアップを確かめてから実行する。

```sh
supabase migration down
```

## 複数件のロールバック

> **警告**: 1 件の場合と同じく、対象 DB の全データが失われる。

```sh
supabase migration down --last 3
```

## マイグレーション履歴の修復

対象 version は位置引数。非対話の実行では `--yes` が必要。

```sh
supabase migration repair <timestamp> --status applied --remote
```

## マイグレーションの統合

> **警告**: `insert` / `update` / `delete`、cron ジョブ、storage バケット、vault の secret は統合結果から落ちる。新しい migration に手で戻す。

```sh
supabase migration squash
```

> **警告**: 統合後はロールバックが困難になる。チーム開発では他メンバーと調整の上で実行すること。

## スキーマ差分の表示

```sh
supabase db diff
```

## スキーマ差分をマイグレーションファイルとして保存

```sh
supabase db diff -f <migration-name>
```

## リモートとのスキーマ差分を表示

```sh
supabase db diff --remote
```

## リモートからスキーマをマイグレーションとして取得

```sh
supabase db pull --remote
```

## リモートスキーマを宣言型スキーマのツリーとして取得

> **警告**: pg-delta を opt out しているプロジェクト（legacy `migra` エンジン）では実行しない。`[db.migrations].schema_paths` が書き出したツリーを指すようになり、次回の `db diff` が依存順序を解決できず失敗する。

```sh
supabase db pull --remote --declarative
```

マイグレーションは作成せず、`supabase/schemas`（`experimental.pgdelta.declarative_schema_path` で変更可）のスキーマファイルを置き換える。

## 宣言型スキーマから新規マイグレーションを生成

```sh
supabase db schema declarative sync -f <name> --no-apply
```

宣言型スキーマファイルとマイグレーション履歴を比較して生成する（ライブ DB は読まない）。pg-delta（既定）が必要。legacy migra に opt out している場合は `--experimental` で 1 回だけ pg-delta を使える。

## 既存 DB から宣言型スキーマを生成

> **警告**: `--overwrite` は確認なしで既存の宣言型スキーマファイルを上書きする。

```sh
supabase db schema declarative generate --remote --overwrite
```

pg-delta（既定）が必要（legacy migra では `--experimental` で単発実行）。スクリプトでは対象を明示する（CLI v3 はローカルが既定、リモートは `--remote`。`--local` / `--linked` / `--db-url` は deprecated）。

## ローカルのマイグレーションをリモートに適用

```sh
supabase db push --remote
```

## リモート適用前の確認（ドライラン）

```sh
supabase db push --remote --dry-run
```

## シードデータも含めてリモートに適用

```sh
supabase db push --remote --include-seed
```

## ローカルデータベースのリセット

```sh
supabase db reset
```

全マイグレーションを最初から再適用し、`seed.sql` を実行する。

## リモートデータベースのスキーマをダンプ

```sh
supabase db dump --remote -f schema.sql
```

## データのみダンプ

```sh
supabase db dump --remote --data-only -f data.sql
```

## データベーススキーマのリント

```sh
supabase db lint
```

## 特定スキーマのリント

```sh
supabase db lint --schema public
```

## エラーのみ表示してリント

```sh
supabase db lint --level error
```

## 既知の missing-relation エラーを無視して lint（CLI 3.6.0）

```sh
supabase db lint --ignore '42P01:pg_temp.' --fail-on error
```
