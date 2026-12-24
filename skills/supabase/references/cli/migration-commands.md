# Supabase CLI: マイグレーションコマンド

## Signature / Usage

```bash
supabase migration <command> [flags]
```

各コマンドは以下の節に記載する。

## supabase migration new

新しいマイグレーションファイルを作成する。タイムスタンプ付きの空の SQL ファイルが生成される。

```bash
supabase migration new <name>
```

### 引数

| 引数 | 説明 |
|------|------|
| `name` | マイグレーション名（スネークケース推奨）。`/` と `\` を含む名前は拒否される（3.7.0 以降） |

### 使用例

```bash
# 新規マイグレーション作成
supabase migration new create_users_table

# 生成されるファイル
# supabase/migrations/20240101120000_create_users_table.sql
```

### 生成されたファイルにSQLを記述

```sql
-- supabase/migrations/20240101120000_create_users_table.sql
CREATE TABLE public.users (
    id uuid DEFAULT gen_random_uuid() PRIMARY KEY,
    name text NOT NULL,
    email text UNIQUE NOT NULL,
    created_at timestamptz DEFAULT now()
);

-- RLS 有効化
ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;

-- RLS ポリシー
CREATE POLICY "Users can read own data" ON public.users
    FOR SELECT USING (auth.uid() = id);
```

## supabase migration up

未適用のマイグレーションをローカルデータベースに適用する。

```bash
supabase migration up
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--include-all` | 適用先の migration history に無い migration をすべて含める |
| `--remote[=<ref\|branch\|url>]` | リモートを対象にする（ローカルが既定） |

### 使用例

```bash
# 未適用のマイグレーションを適用
supabase migration up

# history テーブルに無いマイグレーションをすべて含めて適用
supabase migration up --include-all
```

### 出力例

```
Applying migration 20240101120000_create_users_table.sql...
Applying migration 20240102080000_add_posts_table.sql...
Applied 2 migrations.
```

## supabase migration down

マイグレーションをロールバック（巻き戻し）する。

```bash
supabase migration down
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--last <n>` | 戻すマイグレーション数（デフォルト: 1） |
| `--remote[=<ref\|branch\|url>]` | リモートを対象にする（ローカルが既定） |

### 使用例

```bash
# 直近1件をロールバック
supabase migration down

# 直近3件をロールバック
supabase migration down --last 3
```

### 注意事項

- **DB の全データが失われる**。ユーザースキーマをすべて drop し、`auth` のテーブル（ユーザーなど）も空にしてから、`--last` で戻した先の version まで migration と seed を適用し直す。down 用の SQL は使わない
- `--last` は適用済みの migration 数より小さくする。全件を戻すときは `supabase db reset` を使う
- ローカル対象では確認が出ない。`--remote` では確認が出る（非対話では `--yes`）。リモートで実行する前に対象とバックアップを確かめる
- Source: https://github.com/supabase/cli/blob/v3.8.0/apps/cli/src/commands/migration/down/down.handler.ts 、 https://supabase.com/docs/guides/local-development/cli/migrating-to-v3.md （取得日 2026-12-24）

## supabase migration list

マイグレーションの一覧と適用状態を表示する。

```bash
supabase migration list
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--remote` | リモートの履歴を対象にする（CLI v3。ローカルが既定。出力の 2 列目は `Remote` / `Local DB`） |
| `--password <password>` | DB パスワード（リモート比較時） |

### 使用例

```bash
# ローカルとリモートのマイグレーション状態を比較
supabase migration list --remote
```

### 出力例

```
        LOCAL      │     REMOTE     │     TIME (UTC)
  ─────────────────┼────────────────┼──────────────────────
    20240101120000  │ 20240101120000 │ 2024-01-01 12:00:00
    20240102080000  │ 20240102080000 │ 2024-01-02 08:00:00
    20240103150000  │                │ 2024-01-03 15:00:00
```

| 状態 | 説明 |
|------|------|
| LOCAL と REMOTE 両方に表示 | ローカル・リモート両方で適用済み |
| LOCAL のみ | ローカルにあるがリモート未適用 |
| REMOTE のみ | リモートにあるがローカルにない（同期が必要） |

## supabase migration fetch

Fetch migration files from history table.

```bash
supabase migration fetch [flags]
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--remote[=<ref\|branch\|url>]` | 指定したリモート DB の履歴から取得（省略時はローカル DB） |

### Notes

- 対象はローカル DB が既定。`--db-url` / `--linked` / `--local` / `--project-ref` は deprecated（v4 で削除）
- v3 では `supabase pull` が `config pull` / `db pull` / `migration fetch` / `functions download` をまとめて実行する
- Source: https://supabase.com/docs/guides/local-development/cli/migrating-to-v3.md （取得日 2026-12-24）。フラグは `supabase@3.8.0` の `migration fetch -h` で確認

## supabase migration repair

マイグレーション履歴の整合性を修復する。ローカルとリモートでマイグレーションの状態が不一致の場合に使用。

```bash
supabase migration repair
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--remote[=<ref\|branch\|url>]` | リモートの履歴を修復（ローカルが既定） |
| `--yes` | 確認プロンプトを承認（非対話・JSON・agent 実行では必須） |
| `--status <status>` | マイグレーションのステータスを設定（`applied`, `reverted`） |
| `<version...>` | 対象のマイグレーションバージョン（位置引数） |
| `--password <password>` | DB パスワード |

### 使用例

```bash
# リモートのマイグレーション履歴を「適用済み」に修正
supabase migration repair 20240101120000 --status applied --remote

# リモートのマイグレーション履歴を「未適用」に修正
supabase migration repair 20240103150000 --status reverted --remote
```

### ユースケース

- リモートで手動 SQL 実行後、マイグレーション履歴と実際のスキーマが不一致
- マイグレーション適用が途中で失敗し、履歴が不整合

## supabase migration squash

複数のマイグレーションを1つに統合する。開発中に増えたマイグレーションをまとめてクリーンにする際に使用。

```bash
supabase migration squash
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--version <version>` | この指定バージョンまでのマイグレーションを統合 |
| `--remote[=<ref\|branch\|url>]` | リモートを対象にする（ローカルが既定）。リモートのマイグレーション履歴も更新する |
| `--password <password>` | DB パスワード（`--remote` でプロジェクトを指定する場合のみ） |

### 使用例

```bash
# 全マイグレーションを統合
supabase migration squash

# 特定バージョンまでのマイグレーションを統合
supabase migration squash --version 20240103150000

# 統合し、リモートのマイグレーション履歴も更新
supabase migration squash --remote
```

### 動作

1. 対象マイグレーションの SQL を1つのファイルにまとめる
2. 元のマイグレーションファイルを削除
3. 統合後のマイグレーションファイルを生成
4. `--remote` 指定時のみ、リモートのマイグレーション履歴を統合後のマイグレーションに置き換える（確認あり。非対話では `--yes`）。既定のローカル対象はファイルの統合のみで、リモートの履歴は `supabase migration repair --status applied --remote` で修復する

### 注意事項

- `--remote` はリモートの履歴を書き換えるだけで統合後の SQL は適用しないため、統合対象がリモートで適用済みであることを事前に確認する
- 統合結果は schema だけのダンプに相当する。`insert` / `update` / `delete`、cron ジョブ、storage バケット、vault の secret は落ちるため、新しい migration に手で戻す
- 統合後はロールバックが難しくなる
- チーム開発では他メンバーと調整の上で実行すること
- Source: https://github.com/supabase/cli/blob/v3.8.0/apps/cli/docs/supabase/migration/squash.md （取得日 2026-12-24）。フラグは `supabase@3.8.0` の `migration squash -h` で確認

## マイグレーションワークフロー

### パターン1: コードファーストでマイグレーション作成

```bash
# 1. 空のマイグレーションファイルを作成
supabase migration new create_users_table

# 2. SQL を手動で記述
# supabase/migrations/20240101120000_create_users_table.sql

# 3. ローカルに適用
supabase migration up

# 4. リモートにプッシュ
supabase db push --remote
```

### パターン2: GUI 操作からマイグレーション生成

```bash
# 1. Supabase Studio (localhost:54323) で GUI 操作
# テーブル作成、カラム追加など

# 2. 差分をマイグレーションとして保存
supabase db diff -f create_users_table

# 3. 生成されたマイグレーションを確認・修正

# 4. リモートにプッシュ
supabase db push --remote
```

### パターン3: リモートからローカルに同期

```bash
# 1. リモートプロジェクトにリンク
supabase link --project-ref <ref>

# 2. リモートのスキーマをマイグレーションとして取得
supabase db pull --remote

# 3. ローカルに適用
supabase db reset
```

## Related

- [db コマンド](./db-commands.md) — db diff / push
- [マイグレーション戦略](../deployment/database-migrations.md) — マイグレーション運用
- [宣言的スキーマ](../local-dev/declarative-schemas.md) — スキーマ管理
