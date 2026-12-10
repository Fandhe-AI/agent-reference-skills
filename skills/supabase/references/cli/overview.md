# Supabase CLI 概要

## Signature / Usage

### インストール

### npm

```bash
npm install -g supabase
```

### Homebrew (macOS / Linux)

```bash
brew install supabase/tap/supabase
```

### Scoop (Windows)

```powershell
scoop bucket add supabase https://github.com/supabase/scoop-bucket.git
scoop install supabase
```

### バージョン確認

```bash
supabase --version
```

### アップデート

```bash
# npm
npm update -g supabase

# Homebrew
brew upgrade supabase

# Scoop
scoop update supabase
```

## 認証

### ログイン

```bash
supabase login
```

ブラウザが開き、Personal Access Token の入力を求められる。トークンは Supabase Dashboard > Account > Access Tokens で生成。

### トークン直接指定

```bash
supabase login --token <access_token>
```

### 環境変数によるトークン設定

```bash
export SUPABASE_ACCESS_TOKEN=<access_token>
```

## グローバルフラグ

全てのコマンドで使用可能なフラグ。

| フラグ | 短縮 | 説明 |
|-------|------|------|
| `--debug` | | デバッグ出力を有効化 |
| `--workdir <path>` | | 作業ディレクトリを指定（デフォルト: カレントディレクトリ） |
| `--experimental` | | 実験的機能を有効化 |
| `--project-id <ref>` | `-p` | プロジェクト参照IDを指定（v3 で `gen types` では deprecated、`--remote=<ref>` を使用） |
| `--remote[=<ref\|url>]` | | v3 でリモート対象を指定（`db push/pull/diff/reset/dump/lint`、`gen types`、`migration list/repair/squash`、`test db`、`db query`） |
| `--yes` | | ホスト変更の確認を承認。非対話・JSON・agent 実行では必須（環境変数 `SUPABASE_YES` はシェルで設定した場合のみ有効、`supabase/.env` は不可） |
| `--dns-resolver <resolver>` | | DNS リゾルバを指定（`native`, `https`） |
| `--help` | `-h` | ヘルプを表示 |

### `--debug` の使い方

```bash
supabase start --debug
```

Docker コマンドの詳細や HTTP リクエストの内容が表示される。トラブルシューティングに有用。

### `--workdir` の使い方

```bash
supabase start --workdir /path/to/project
```

`supabase` ディレクトリが存在するプロジェクトルートを指定する。

### `--dns-resolver` の使い方

```bash
supabase db push --dns-resolver https
```

DNS 解決に問題がある場合（VPN 環境など）に `https` を指定すると、HTTPS over DNS を使用。

## コマンド一覧

### ローカル開発

| コマンド | 説明 |
|---------|------|
| `supabase init` | プロジェクト初期化 |
| `supabase start` | ローカル環境起動 |
| `supabase stop` | ローカル環境停止 |
| `supabase status` | 状態確認 |
| `supabase link` | リモートプロジェクトリンク |
| `supabase bootstrap [template]` | スターターテンプレートから Supabase プロジェクトを作成 |
| `supabase services` | 全 Supabase サービスのバージョン表示 |
| `supabase completion <bash\|zsh\|fish\|powershell>` | シェル補完スクリプト生成 |

### データベース

| コマンド | 説明 |
|---------|------|
| `supabase db start` | ローカル Postgres 起動 |
| `supabase db schema declarative sync` | 宣言的スキーマから migration 生成（pg-delta、experimental） |
| `supabase db schema declarative generate` | DB から宣言的スキーマを export（pg-delta、experimental） |
| `supabase db diff` | スキーマ差分 |
| `supabase db dump` | スキーマダンプ |
| `supabase db lint` | リンティング |
| `supabase db pull` | リモートスキーマ取得 |
| `supabase db push` | マイグレーション適用 |
| `supabase db reset` | リセット |

### マイグレーション

| コマンド | 説明 |
|---------|------|
| `supabase migration new` | 新規作成 |
| `supabase migration up` | 適用 |
| `supabase migration down` | ロールバック |
| `supabase migration list` | 一覧 |
| `supabase migration fetch` | history テーブルから migration ファイルを取得 |
| `supabase migration repair` | 修復 |
| `supabase migration squash` | 統合 |

### Edge Functions

| コマンド | 説明 |
|---------|------|
| `supabase functions new` | 関数作成 |
| `supabase functions serve` | ローカル実行 |
| `supabase functions deploy` | デプロイ |
| `supabase functions delete` | 削除 |
| `supabase functions download` | ダウンロード |

### 型生成

| コマンド | 説明 |
|---------|------|
| `supabase gen types typescript` | TypeScript 型生成 |

### 検査

| コマンド | 説明 |
|---------|------|
| `supabase inspect db` | DB 検査（`index-stats` / `table-stats` / `role-stats` / `traffic-profile` を追加。旧名は deprecated） |
| `supabase inspect report` | 総合レポート |

### プロジェクト管理

| コマンド | 説明 |
|---------|------|
| `supabase projects` | プロジェクト管理 |
| `supabase orgs` | 組織管理 |
| `supabase secrets` | シークレット管理 |
| `supabase storage` | Storage 管理 |

### ブランチ管理

| コマンド | 説明 |
|---------|------|
| `supabase branches create` | プレビューブランチ作成 |
| `supabase branches list` | ブランチ一覧 |
| `supabase branches get` | ブランチ詳細取得 |
| `supabase branches update` | ブランチ更新 |
| `supabase branches pause` | ブランチ一時停止 |
| `supabase branches unpause` | ブランチ再開 |
| `supabase branches delete` | ブランチ削除 |

### シード

| コマンド | 説明 |
|---------|------|
| `supabase seed buckets` | 設定ファイルからストレージバケットをシード |

### 設定管理

| コマンド | 説明 |
|---------|------|
| `supabase config push` | ローカル config をリモートプロジェクトに反映 |
| `supabase config validate` | config ファイルを検査（行番号付きで全件報告、ローカルのみ） |
| `supabase config convert` | `config.toml` と `config.jsonc` を相互変換 |
| `supabase config diff` / `config pull` | リモートとの差分表示 / リモート設定の取り込み |

### その他

| コマンド | 説明 |
|---------|------|
| `supabase test db` | DB テスト実行 (pgTAP) |
| `supabase test new` | テストファイル新規作成 |
| `supabase sso` | SSO 設定 |
| `supabase network-bans` | ネットワークバン管理 |
| `supabase network-restrictions` | ネットワーク制限 |
| `supabase ssl-enforcement` | SSL 強制設定 |
| `supabase vanity-subdomains` | Vanity Subdomain 管理 |
| `supabase domains` | カスタムドメイン管理（activate / create / get / reverify / delete） |
| `supabase postgres-config` | Postgres 設定の上書き管理（get / update / delete） |
| `supabase snippets` | SQL スニペット |
| `supabase skill display [topic]` | CLI 版に対応する agent 向けガイドを Markdown で出力（topic: overview / db-query / functions / local-dev / migrations / storage / test-db） |

### 実験的: supabase stack

v3 公式 CLI リファレンスには未掲載（ガイドは experimental として現存）。CLI 3.6.0 では `experimental.stack.enabled = true`（`config.jsonc`）または `SUPABASE_EXPERIMENTAL_STACK_ENABLED=1` が無いと `supabase stack` は未知のサブコマンドになる（実測。旧記述は以下のとおり v3.2〜3.4 の形で未再確認）。`[experimental] stack = true`（`config.toml`）または `SUPABASE_EXPERIMENTAL_STACK=1` で `supabase stack` コマンド群（list / destroy / prepare / start / status / logs / restart / stop）が有効になり、`supabase start` / `status` / `stop` がそのエイリアスになる。不安定で CLI の互換性保証の対象外。詳細は [ローカル開発コマンド](./local-dev.md) を参照。

## Notes

- 本ページの対象バージョンは CLI v3.6.0（npm latest、2026-12-10 公開。v3.0.0 = 2026-11-02、v3.1.0 = 2026-11-09、v3.5.0 = 2026-12-01。取得日 2026-12-10）。コマンド一覧に 3.2.0〜3.6.0 で追加された `config validate` / `config convert` / `skill display` を反映。その他の差分は各コマンドのページの Notes を参照。コマンド一覧の本体は v2.121.0 時点で確認したもので、v3 では追加分のみ反映している
- Migration (v2 → v3): データベース系コマンドはローカルが既定。リモート対象は `--remote`（`--remote=<ref>` / `--remote=<url>`）。`--local` は no-op、`--linked` / `--project-ref` / `--db-url` / `gen types --project-id` は deprecated（v4 で削除）。`link` の `--project-ref` は引き続き利用可
- Migration (v2 → v3): ホストを変更する操作は確認が必須（既定 No）。非対話・JSON・agent 実行は `--yes` が必要。`--output` / `-o` は `pull` / `config pull` / `config diff` で非対応（`--output-format json|stream-json`）
- Migration (v2 → v3): 削除コマンド・フラグ — `db remote commit` / `db remote changes`、`db branch *`、`gen keys`、`inspect db total-index-size` / `total-table-sizes` / `table-index-sizes`、`db diff --use-pg-schema`、`db pull --use-pg-delta` / `--experimental`、`functions download --legacy-bundle`
- v3.2.0 / v3.5.0 で local DB の Postgres 13 / 14 は非対応（`db.major_version` は 15 以降）。v3.3.0 で `supabase stack` の `--stack-id` 削除、`gen types --lang swift` の `SUPABASE_TYPEGEN` 削除。Source: https://github.com/supabase/cli/releases （v3.2.0〜v3.6.0 のリリースノート、取得日 2026-12-10）
- 新設: `supabase pull`（`config pull` / `db pull` / `migration fetch` / `functions download` をまとめて実行）
- 旧記述: 本ページのコマンド一覧の対象バージョンは CLI v2.121.0（GitHub リリースタグ `v2.121.0` と公式 CLI リファレンスで確認）
- 公式 CLI リファレンス（llms/cli.txt）にフラグ表は無いため、新規コマンドのフラグは各コマンド定義（`command.ts`）に記載があるものだけを他ページに掲載

## 設定ファイル

`supabase init` で生成される `supabase/config.jsonc`（v3.4.0 以降。それ以前、および `supabase config convert --to toml` で変換した場合は `supabase/config.toml`）がプロジェクトの設定ファイル。以下の例は TOML 表記。

```toml
[project]
id = "your-project-ref"

[api]
port = 54321
schemas = ["public", "graphql_public"]
extra_search_path = ["public", "extensions"]
max_rows = 1000

[db]
port = 54322
major_version = 15

[studio]
port = 54323

[auth]
site_url = "http://localhost:3000"
additional_redirect_urls = ["https://localhost:3000"]

[auth.email]
enable_signup = true
double_confirm_changes = true
enable_confirmations = false
```

## Related

- [ローカル開発](./local-dev.md) — supabase init / start / stop
- [project コマンド](./project-commands.md) — プロジェクト管理
