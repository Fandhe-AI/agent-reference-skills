# データベースマイグレーション

## マイグレーション戦略

Supabase CLI を使用してマイグレーションを管理する。マイグレーションファイルは `supabase/migrations/` に格納される。

## ローカルでのマイグレーション作成

### 新規マイグレーションの作成

```bash
# 空のマイグレーションファイルを作成
supabase migration new create_posts_table
```

生成されるファイル: `supabase/migrations/<timestamp>_create_posts_table.sql`

```sql
-- supabase/migrations/20240101000000_create_posts_table.sql
CREATE TABLE public.posts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  title TEXT NOT NULL,
  content TEXT,
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);

ALTER TABLE public.posts ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read all posts"
  ON public.posts FOR SELECT
  USING (true);

CREATE POLICY "Users can create own posts"
  ON public.posts FOR INSERT
  WITH CHECK (auth.uid() = user_id);
```

### diff からマイグレーションを生成

ローカルデータベースの変更を検出してマイグレーションを生成する。

```bash
# Studio UI でスキーマを変更した後
supabase db diff -f add_posts_index
```

生成されたマイグレーションファイルを確認してコミットする。

## リモートへの適用

### supabase db push

```bash
# リンク済みプロジェクトにマイグレーションを適用
supabase db push --remote
```

### 動作の仕組み

1. `supabase_migrations.schema_migrations` テーブルで適用済みマイグレーションを確認
2. 未適用のマイグレーションを順番に実行
3. 各マイグレーションをトランザクション内で実行
4. 失敗した場合はロールバック

### 注意事項

- `db push` はローカル DB が既定（CLI v3）。`--remote` を付けるとリモートデータベースに直接適用される。非対話・CI では `--yes` も必要
- 本番環境への適用は CI/CD パイプラインを通じて行うことを推奨
- `--dry-run` フラグで適用内容を事前確認できる

```bash
supabase db push --dry-run --remote
```

## CI/CD パイプライン

### GitHub Actions

この例は、main への push のたびに、未適用の migration を承認なしで本番へ適用する。承認を挟む場合は、先に GitHub の environment を作って Required reviewers を設定し、その名前を job の `environment:` に指定する（未作成の名前を書くと、保護ルールの無い environment が自動で作られ、承認なしで進む）。GitHub Free / Pro / Team では、Required reviewers は public リポジトリでしか使えない。

Adapted (not in the official docs): `actions/checkout` and `supabase/setup-cli` are pinned to commit SHAs and the project ref variable is quoted.

```yaml
# .github/workflows/production.yml
name: Deploy Migrations to Production

on:
  push:
    branches:
      - main
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest

    env:
      SUPABASE_ACCESS_TOKEN: ${{ secrets.SUPABASE_ACCESS_TOKEN }}
      SUPABASE_DB_PASSWORD: ${{ secrets.PRODUCTION_DB_PASSWORD }}
      SUPABASE_PROJECT_ID: ${{ secrets.PRODUCTION_PROJECT_ID }}

    steps:
      - uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2

      - uses: supabase/setup-cli@689adcfb80d947100a1eab127289b97d1fb07b13 # v3.2.0
        with:
          version: latest

      - run: supabase link --project-ref "$SUPABASE_PROJECT_ID"
      - run: supabase db push --yes --remote
```

### 必要なシークレット

- `SUPABASE_ACCESS_TOKEN`: Supabase のアクセストークン（ダッシュボードの Account → Access Tokens で生成）
- `PRODUCTION_PROJECT_ID`: プロジェクトの参照 ID
- `PRODUCTION_DB_PASSWORD`: データベースパスワード（`SUPABASE_DB_PASSWORD` として渡す）

## ロールバック

### 手動ロールバック

`supabase migration down` は DB を作り直して全データを失うため、本番では使わず、逆マイグレーションを作成する。

```bash
supabase migration new rollback_posts_table
```

```sql
-- supabase/migrations/20240102000000_rollback_posts_table.sql
DROP TABLE IF EXISTS public.posts;
```

### ロールバックのベストプラクティス

- 各マイグレーションに対応する逆マイグレーションを用意しておく
- 破壊的変更（DROP TABLE, DROP COLUMN 等）は段階的に行う
- データの削除を伴う変更は特に慎重に行う

### 緊急ロールバック

SQL エディタまたは `psql` で直接修正する。

```bash
psql "postgresql://postgres:<password>@db.<ref>.supabase.co:5432/postgres" \
  -f rollback.sql
```

## ベストプラクティス

- マイグレーションは小さく、アトミックに保つ
- 各マイグレーションは独立して実行可能にする
- 破壊的変更は複数のマイグレーションに分割する（例: カラム名変更 → 新カラム追加 → データ移行 → 旧カラム削除）
- マイグレーションファイルは一度コミットしたら変更しない
- RLS ポリシーはマイグレーションに含める

## Notes

- CLI v3 の対象指定: ローカルが既定、リモートは `--remote`。CI のような非対話の実行で確認を通すには `--yes`
- Source: https://supabase.com/docs/guides/deployment/database-migrations.md 、 https://supabase.com/docs/guides/deployment/managing-environments.md 、 https://supabase.com/docs/guides/local-development/cli/migrating-to-v3.md （取得日 2026-12-24）
- Source（environment の承認）: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments （取得日 2026-12-24）
- Adapted workflow: `actions/checkout` is moved from the official `@v4` to the v6.0.2 commit SHA and `supabase/setup-cli` from `@v1` to the v3.2.0 commit SHA, and the project ref variable is quoted.

## 関連

- [CLI migration コマンド](../cli/migration-commands.md) — マイグレーション CLI
- [CLI db コマンド](../cli/db-commands.md) — db diff / push
- [宣言的スキーマ](../local-dev/declarative-schemas.md) — スキーマ管理
