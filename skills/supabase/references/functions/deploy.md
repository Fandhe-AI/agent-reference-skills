# Edge Functions デプロイ

Edge Functions の本番環境へのデプロイ方法と設定。

## 概要

Edge Functions は Supabase CLI を使って本番環境にデプロイする。`supabase functions deploy` コマンドで個別または一括デプロイが可能。`config.toml` で関数ごとの設定（JWT 検証、Import Map）を管理する。CI/CD パイプラインでの自動デプロイも GitHub Actions 等で構築できる。

### CLI でのデプロイ

```bash
# 特定の関数をデプロイ
supabase functions deploy hello-world

# すべての関数を一括デプロイ
supabase functions deploy

# JWT 検証を無効化してデプロイ
supabase functions deploy hello-world --no-verify-jwt

# Import Map を指定してデプロイ
supabase functions deploy hello-world --import-map ./supabase/functions/import_map.json
```

### config.toml での関数設定

```toml
# supabase/config.toml

[functions.hello-world]
verify_jwt = false         # JWT 検証を無効化
import_map = "./import_map.json"  # Import Map を指定

[functions.protected-function]
verify_jwt = true          # JWT 検証を有効化（デフォルト）
```

## コード例

### GitHub Actions での自動デプロイ

Adapted (not in the official docs): `actions/checkout` and `supabase/setup-cli` are pinned to commit SHAs, `PROJECT_ID` comes from the `SUPABASE_PROJECT_ID` secret instead of a literal, and the variable is quoted.

```yaml
name: Deploy Function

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
      PROJECT_ID: ${{ secrets.SUPABASE_PROJECT_ID }}

    steps:
      - uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2

      - uses: supabase/setup-cli@689adcfb80d947100a1eab127289b97d1fb07b13 # v3.2.0
        with:
          version: latest

      - run: supabase functions deploy --remote="$PROJECT_ID" --yes
```

### 特定の関数のみデプロイする GitHub Actions

Adapted (not in the official docs): adds a `paths:` filter and a function name, renames the workflow, pins `actions/checkout` and `supabase/setup-cli` to commit SHAs, reads `PROJECT_ID` from the `SUPABASE_PROJECT_ID` secret, and quotes the variable.

```yaml
name: Deploy Specific Function

on:
  push:
    branches:
      - main
    paths:
      - 'supabase/functions/hello-world/**'
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest

    env:
      SUPABASE_ACCESS_TOKEN: ${{ secrets.SUPABASE_ACCESS_TOKEN }}
      PROJECT_ID: ${{ secrets.SUPABASE_PROJECT_ID }}

    steps:
      - uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2

      - uses: supabase/setup-cli@689adcfb80d947100a1eab127289b97d1fb07b13 # v3.2.0
        with:
          version: latest

      - run: supabase functions deploy hello-world --remote="$PROJECT_ID" --yes
```

### 関数の削除

```bash
supabase functions delete hello-world
```

## 注意点

- `--no-verify-jwt` を使うと、認証なしで関数にアクセス可能になるため、Webhook 受信やパブリック API 用途に限定すること
- 設定値の優先順位は CLI フラグ > シェルの環境変数 > プロジェクトの env ファイル > `config.toml` / `config.json` > 既定（CLI v3）
- 関数サイズの上限は、CLI でローカルにバンドルする場合 20MB、サーバー側でバンドルする場合（Management API / Dashboard）5MB
- `_shared/` ディレクトリ内のファイルは関数としてデプロイされない
- アンダースコア `_` で始まるディレクトリは関数として扱われない
- デプロイには `SUPABASE_ACCESS_TOKEN` が必要（`supabase login` で取得）
- 既定の対象は `supabase link` でリンクしたプロジェクト。別のプロジェクトは `--remote=<ref|branch>` で指定する（`--project-ref` は deprecated）
- 非対話・agent 実行では `--yes` が必要
- Adapted workflow (deploy all functions): `actions/checkout` is moved from the official `@v4` to the v6.0.2 commit SHA and `supabase/setup-cli` from `@v1` to the v3.2.0 commit SHA, `PROJECT_ID` comes from the `SUPABASE_PROJECT_ID` secret, and the variable is quoted.
- Adapted workflow (deploy a specific function): in addition to the changes above, adds a `paths:` filter and a function name and renames the workflow.

### 無変更の deploy のスキップ

- Management API の `/deploy` エンドポイントは、ソースが変わっていない関数のバンドル処理を省く。判定は関数メタデータの `source_sha256`（ソースとメタデータから計算）で、`ezbr_sha256` は判定に使わない
- `npm:@supabase/server` のように版を固定しない依存は、再 deploy しても再バンドルされず前回の版のまま。版を固定するか `/deploy?forceBundle=true` を使う
- 関数の version は、ソースが変わるか `forceBundle=true` のときだけ上がる
- Source: https://supabase.com/changelog/edge-functions-skip-unchanged-deploys.md （2026-12-14 公開、取得日 2026-12-24）
- Source: https://supabase.com/docs/guides/functions/deploy.md 、 https://supabase.com/docs/guides/functions/limits.md 、 https://supabase.com/docs/guides/local-development/cli/migrating-to-v3.md （取得日 2026-12-24）

## 関連

- [クイックスタート](./quickstart.md)
- [シークレット管理](./secrets.md)
- [認証・CORS](./auth.md)
- [実装例](./examples.md)
