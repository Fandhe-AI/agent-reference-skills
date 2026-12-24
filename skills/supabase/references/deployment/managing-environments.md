# 環境管理

## 概要

Supabase では、各環境（Local / Staging / Production）を個別のプロジェクトとして管理する。マイグレーションファイルを共通のリポジトリで管理し、各環境に同期する。

## Local → Staging → Production フロー

### 全体の流れ

```
Local Development
  ↓ supabase db diff / migration new
Git Repository (migrations/)
  ↓ CI/CD (develop branch)
Staging Project
  ↓ CI/CD (main branch)
Production Project
```

### 1. ローカル開発

```bash
# ローカルサービス起動
supabase start

# Studio UI でスキーマを変更
# http://localhost:54323

# 変更からマイグレーション生成
supabase db diff -f add_new_feature

# ローカルでリセット＆テスト
supabase db reset
```

### 2. ステージング環境へのデプロイ

```bash
# ステージングプロジェクトにリンク
supabase link --project-ref <staging-project-ref>

# マイグレーション適用
supabase db push --remote
```

### 3. 本番環境へのデプロイ

```bash
# 本番プロジェクトにリンク
supabase link --project-ref <production-project-ref>

# マイグレーション適用
supabase db push --remote
```

## プロジェクト間のマイグレーション同期

### ブランチ戦略

```
main        → Production
develop     → Staging
feature/*   → Local Development
```

### CI/CD 設定例

Adapted (not in the official docs): `actions/checkout` and `supabase/setup-cli` are pinned to commit SHAs and the project ref variable is quoted.

```yaml
# .github/workflows/staging.yml
name: Deploy Migrations to Staging

on:
  push:
    branches:
      - develop
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest

    env:
      SUPABASE_ACCESS_TOKEN: ${{ secrets.SUPABASE_ACCESS_TOKEN }}
      SUPABASE_DB_PASSWORD: ${{ secrets.STAGING_DB_PASSWORD }}
      SUPABASE_PROJECT_ID: ${{ secrets.STAGING_PROJECT_ID }}

    steps:
      - uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2

      - uses: supabase/setup-cli@689adcfb80d947100a1eab127289b97d1fb07b13 # v3.2.0
        with:
          version: latest

      - run: supabase link --project-ref "$SUPABASE_PROJECT_ID"
      - run: supabase db push --yes --remote
```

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

## 環境変数管理

### アプリケーション側

```bash
# .env.local (ローカル開発)
NEXT_PUBLIC_SUPABASE_URL=http://localhost:54321
NEXT_PUBLIC_SUPABASE_ANON_KEY=<local-anon-key>

# .env.staging
NEXT_PUBLIC_SUPABASE_URL=https://<staging-ref>.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=<staging-anon-key>

# .env.production
NEXT_PUBLIC_SUPABASE_URL=https://<prod-ref>.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=<prod-anon-key>
```

### Supabase CLI 側

```bash
# .env に CLI 用の環境変数を設定
SUPABASE_ACCESS_TOKEN=<access-token>
SUPABASE_DB_PASSWORD=<db-password>
```

### シークレットの管理

```bash
# Edge Functions のシークレットを環境ごとに設定
supabase secrets set MY_SECRET=staging_value --remote=<staging-ref>
supabase secrets set MY_SECRET=production_value --remote=<prod-ref>
```

## 環境間の差異管理

### 環境固有の設定

`supabase/config.toml` はローカル開発用。リモート環境の設定はダッシュボードまたは CLI で管理する。

### シードデータ

- `supabase/seed.sql`: ローカル開発とプレビューブランチ用
- ステージング/本番には適用されない

### Edge Functions の環境変数

```typescript
// Edge Function 内で環境を判別
const environment = Deno.env.get('ENVIRONMENT') || 'development'
```

## ベストプラクティス

- すべてのスキーマ変更はマイグレーションファイルとして管理する
- ダッシュボードでの直接変更は避ける（ローカルで作成してプッシュ）
- ステージング環境で十分にテストしてから本番にデプロイする
- 環境変数はバージョン管理に含めない（`.gitignore` に追加）
- CI/CD でマイグレーションの適用を自動化する
- 各環境のプロジェクト参照 ID とパスワードは GitHub Secrets 等で管理する

## Notes

- CLI v3 では `db push` はローカルが既定で、リモートには `--remote` が必要。非対話の実行では `--yes` も必要（`secrets set` を含む）
- Source: https://supabase.com/docs/guides/deployment/managing-environments.md 、 https://supabase.com/docs/guides/local-development/cli/migrating-to-v3.md （取得日 2026-12-24）
- Source（environment の承認）: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments （取得日 2026-12-24）
- Adapted workflows (staging and production): `actions/checkout` is moved from the official `@v4` to the v6.0.2 commit SHA and `supabase/setup-cli` from `@v1` to the v3.2.0 commit SHA, and the project ref variable is quoted.

## 関連

- [Database Branching](../platform/branching.md) — ブランチ環境
- [マイグレーション戦略](./database-migrations.md) — マイグレーション運用
- [CLI ローカル開発](../cli/local-dev.md) — ローカル環境
