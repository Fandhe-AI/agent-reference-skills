# Inspect

リモートデータベースのパフォーマンス診断・検査コマンド。`inspect` はローカル DB が既定のため、リンク済みプロジェクトには `--remote` を付ける。対象 CLI 3.8.0（last verified 2026-12-24）。

## 総合診断レポートの生成

```sh
supabase inspect report --remote
```

## 診断レポートをディレクトリに出力

```sh
supabase inspect report --output-dir ./reports --remote
```

## テーブル/インデックスの肥大化を検出

```sh
supabase inspect db bloat --remote
```

## ブロッキングクエリの表示

```sh
supabase inspect db blocking --remote
```

## 長時間実行中のクエリを表示

```sh
supabase inspect db long-running-queries --remote
```

## 実行時間の外れ値クエリを表示

```sh
supabase inspect db outliers --remote
```

## データベース統計（キャッシュヒット率・合計サイズ・WAL サイズ）の確認

```sh
supabase inspect db db-stats --remote
```

旧 `inspect db cache-hit` の後継。

## インデックス統計（合計サイズ・使用率・スキャン回数・未使用判定）の確認

```sh
supabase inspect db index-stats --remote
```

旧 `inspect db index-usage` / `unused-indexes` / `seq-scans` / `index-sizes` の後継。

## テーブル統計（テーブルサイズ・インデックスサイズ・推定行数）の確認

```sh
supabase inspect db table-stats --remote
```

旧 `inspect db table-sizes` / `table-record-counts` の後継。

## ロール統計の確認

```sh
supabase inspect db role-stats --remote
```

旧 `inspect db role-connections` の後継。

## テーブルの読み書き比率（トラフィックプロファイル）の確認

```sh
supabase inspect db traffic-profile --remote
```

ブロック I/O に基づき各テーブルを Read-Heavy / Write-Heavy / Balanced / Read-Only / Write-Only に分類する。公式 docs では両方の活動があったテーブルのみ表示とあるが、同じ出力例に Read-Only / Write-Only の行も含まれる（上流 docs の記述が矛盾。v2.121.0 時点）。

## VACUUM 統計の確認

```sh
supabase inspect db vacuum-stats --remote
```

## アクティブなロックの確認

```sh
supabase inspect db locks --remote
```

## レプリケーションスロットの確認

```sh
supabase inspect db replication-slots --remote
```

## クエリ呼び出し回数の確認

```sh
supabase inspect db calls --remote
```

## 非推奨コマンド（旧名）

> **注記**: 以下は CLI 3.8.0 で deprecated。新コマンドへ置き換える。`table-index-sizes` / `total-table-sizes` / `total-index-size` は v3 で削除された。

```sh
# 非推奨: inspect db db-stats を使う
supabase inspect db cache-hit --remote

# 非推奨: inspect db index-stats を使う
supabase inspect db index-usage --remote
supabase inspect db unused-indexes --remote
supabase inspect db seq-scans --remote
supabase inspect db index-sizes --remote

# 非推奨: inspect db table-stats を使う
supabase inspect db table-sizes --remote
supabase inspect db table-record-counts --remote

# 非推奨: inspect db role-stats を使う
supabase inspect db role-connections --remote
```
