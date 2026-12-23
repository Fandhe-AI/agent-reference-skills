# Supabase CLI: ローカル開発コマンド

## Signature / Usage

```bash
supabase <init|start|stop|status|link> [flags]
```

各コマンドは以下の節に記載する。

## supabase init

プロジェクトを初期化し、`supabase/` ディレクトリと設定ファイルを生成する。

```bash
supabase init
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `-i, --interactive` | 対話モードで IDE 設定（VS Code / IntelliJ）を構成する（CLI 3.6.0 の `init -h` で確認） |
| `--use-orioledb` | Postgres のストレージエンジンに OrioleDB を使う |
| `--force` | 新しい `supabase/config.jsonc` を書き、既存の `config.jsonc` を置換して `config.json` / `config.toml` を削除する |
| `--with-intellij-settings` | IntelliJ IDEA 用の設定を生成（v2 系のフラグ。CLI 3.6.0 の `init -h` には無い） |
| `--with-vscode-settings` | VS Code 用の設定を生成（v2 系のフラグ。CLI 3.6.0 の `init -h` には無い） |

### 生成されるファイル

```
supabase/
├── config.jsonc         # プロジェクト設定（v3.4.0 以降。それ以前は config.toml）
├── migrations/          # マイグレーションファイル
├── functions/           # Edge Functions
└── seed.sql             # シードデータ
```

### 使用例

```bash
# 新規プロジェクトで初期化
mkdir my-project && cd my-project
supabase init

# IDE 設定を対話的に構成
supabase init --interactive
```

## supabase start

Docker を使用してローカル Supabase 環境を起動する。初回起動時はイメージのダウンロードに時間がかかる。

```bash
supabase start
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--exclude <services>` | 除外するサービス（カンマ区切り） |
| `--ignore-health-check` | ヘルスチェックを無視 |

### 除外可能なサービス

`supabase start`（stack 無効時）の `--exclude` が受け付ける名前は次のとおり（CLI 3.8.0 の `start -h`）。

| サービス名 |
|-----------|
| `gotrue`, `realtime`, `storage-api`, `imgproxy`, `kong`, `mailpit`, `postgrest`, `postgres-meta`, `studio`, `edge-runtime`, `logflare`, `vector`, `supavisor` |

stack が有効なときは名前が異なり、`rest` / `auth` / `realtime` / `storage` / `functions` / `studio` / `mail` / `analytics` / `pooler` を指定する。

### 使用例

```bash
# 全サービス起動
supabase start

# Studio を除外して起動
supabase start --exclude studio

# 複数サービスを除外
supabase start --exclude studio,imgproxy,mailpit
```

### 起動後の出力

```
Started supabase local development setup.

         API URL: http://127.0.0.1:54321
     GraphQL URL: http://127.0.0.1:54321/graphql/v1
          DB URL: postgresql://postgres:postgres@127.0.0.1:54322/postgres
      Studio URL: http://127.0.0.1:54323
    Inbucket URL: http://127.0.0.1:54324
      JWT secret: super-secret-jwt-token-with-at-least-32-characters
        anon key: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
service_role key: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
   S3 Access Key: ...
   S3 Secret Key: ...
       S3 Region: local
```

## supabase stop

ローカル Supabase 環境を停止する。

```bash
supabase stop
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--backup` | DB データをバックアップして停止 |
| `--no-backup` | バックアップなしで停止（デフォルト） |

### 使用例

```bash
# 通常停止
supabase stop

# データをバックアップして停止（次回 start 時に復元）
supabase stop --backup
```

## supabase status

ローカル環境の状態と接続情報を表示する。

```bash
supabase status
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `-o, --output <format>` | 出力形式（`pretty`, `env`, `json`, `toml`, `yaml`） |
| `--override-name <name>` | プロジェクト名を上書き |

### 使用例

```bash
# 通常表示
supabase status

# JSON 形式で出力
supabase status -o json

# 環境変数形式で出力（.env ファイル生成に便利）
supabase status -o env > .env.local

# YAML 形式
supabase status -o yaml
```

### 環境変数形式の出力例

```
API_URL=http://127.0.0.1:54321
GRAPHQL_URL=http://127.0.0.1:54321/graphql/v1
DB_URL=postgresql://postgres:postgres@127.0.0.1:54322/postgres
STUDIO_URL=http://127.0.0.1:54323
INBUCKET_URL=http://127.0.0.1:54324
JWT_SECRET=super-secret-jwt-token-with-at-least-32-characters
ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
SERVICE_ROLE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## supabase link

ローカルプロジェクトをリモートの Supabase プロジェクトにリンクする。`db pull`, `db push`, `functions deploy` などのリモート操作に必要。

```bash
supabase link --project-ref <project-ref>
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--project-ref <ref>` | プロジェクト参照ID またはブランチ名（位置引数 `<ref-or-branch>` でも指定できる） |
| `--skip-pooler` | pooler を使わず直接接続する |

### 使用例

```bash
# プロジェクトリンク
supabase link --project-ref abcdefghijklmnop

# 環境変数でパスワード指定
export SUPABASE_DB_PASSWORD=your-db-password
supabase link --project-ref abcdefghijklmnop
```

### プロジェクト参照IDの確認方法

- Supabase Dashboard の URL: `https://supabase.com/dashboard/project/<project-ref>`
- または `supabase projects list` コマンドで確認

## Notes

- `supabase link --password` は deprecated で無視される（Source: https://supabase.com/docs/guides/local-development/cli/migrating-to-v3.md 、取得日 2026-12-24）
- 3.7.0: `[local] listen_address`（または `SUPABASE_LOCAL_LISTEN_ADDRESS`）で native stack の待ち受けアドレスを `127.0.0.1`（既定）か `0.0.0.0` にする。`0.0.0.0` はこの端末に到達できる相手全員へ API / Studio / database / pooler を公開するため、信頼できるネットワークに限る。Docker / Podman runtime と Docker ベースの `supabase start` は常に全インターフェースで待ち受け、`127.0.0.1` の指定を拒否する
- 3.7.0: `[local.services.database]` の `exclude_preload_libraries` で `shared_preload_libraries` から `auto_explain` / `pg_cron` / `pg_net` / `pg_tle` / `pgaudit` / `plan_filter` / `plpgsql_check` / `timescaledb` を外せる（除外ライブラリの事前ロードが必要な extension がインストール済みだと起動に失敗する。`plpgsql_check` は例外）。`plpgsql_check_preload = "session"` は接続ごとにロードする（既定 `shared`）
- 3.8.0: `[auth.mfa.recovery_codes]`（`enroll_enabled` / `verify_enabled`、既定はどちらも `false`）を追加。`auth.signing_keys_path` は RS256 / ES256 / ES384 / ES512 の鍵を受け付ける。ローカルの Edge Functions は ES512 のトークンをまだ検証できないため、`verify_jwt` が有効な関数は拒否する。`gen signing-key --algorithm` が生成できるのは ES256 / RS256 のみ
- Source: https://github.com/supabase/cli/releases/tag/v3.7.0 、 https://github.com/supabase/cli/releases/tag/v3.8.0 、設定キーは https://github.com/supabase/cli/blob/v3.8.0/apps/cli/schemas/config/v1.json （取得日 2026-12-24）
- CLI v3.0.0 の削除・改名（公式リリースノートで確認）: `[inbucket]` / `INBUCKET_URL` / `inbucket.url` は `[local_smtp]` / `MAILPIT_URL` / `mailpit.url`（旧 `[inbucket]` が残る config.toml は v3 で読み込めず `start` / `stop` / `status` / `db` 系が失敗する。`[remotes.<name>.inbucket]` も改名、キーは不変）、`[experimental] orioledb_version` は `[db] orioledb_version`（環境変数は `SUPABASE_DB_ORIOLEDB_VERSION`）、`linkedin` / `slack` プロバイダーは `linkedin_oidc` / `slack_oidc`、関数ディレクトリ内の `import_map.json` は `deno.json` または `functions.<slug>.import_map`。`project_id` 未設定時のローカルコンテナ・ボリューム名はプロジェクトのフォルダー名基準（`supabase stop` してから upgrade するか `project_id` を設定）
- 公式未確認: `supabase start` 出力・`supabase status -o env` の表示ラベル（`Inbucket URL` / `INBUCKET_URL` が v3 で Mailpit 表記になるか）。上の出力例は v2 系のまま
- v3.4.0: `supabase init` は `supabase/config.jsonc`（先頭に `$schema` 行）を生成する。TOML を保つなら `supabase config convert --to toml`。v3.4.0 以降、legacy backend の `supabase start` と opt-in なしの `supabase init` は experimental なローカル stack への案内を表示する（7 日に 1 回、対話端末または coding agent 実行時のみ）。Source: https://github.com/supabase/cli/releases/tag/v3.4.0（取得日 2026-12-10）
- v3.3.0: `stack` 系コマンドの `--stack-id` は削除され `--stack <name or id>` を使う（`db` / `migration` / `inspect` / `storage` / `gen types` / `test db` / `seed buckets` / `functions serve` も `--stack` または `SUPABASE_STACK` を受け付ける）。v3.2.0 で `supabase stack prune`（ディレクトリの無い stack を破棄、`--dry-run` / `--yes`）が追加。公式 CLI リファレンスに stack の記載は無く、`[experimental] stack = true` か `SUPABASE_EXPERIMENTAL_STACK_ENABLED=1` が無いと `stack` のサブコマンドは使えない。リリースノート（Source: https://github.com/supabase/cli/releases/tag/v3.3.0 / v3.2.0、取得日 2026-12-10）由来で、有効化の設定は下記のとおり
- Source: https://github.com/supabase/cli/releases/tag/v3.0.0（取得日 2026-11-14）。`--remote` 等のフラグ変更は https://supabase.com/llms/cli.txt
- `supabase link --project-ref` は v3 公式で引き続き利用可。それ以外のコマンドの `--project-ref` / `--linked` / `--db-url` は deprecated（v4 で削除、`--remote` を使用）。`supabase stop --all` で全ローカルプロジェクトを停止（`--no-backup` 併用で全データ削除）
- 実験的な `supabase stack` コマンド（v3 公式 CLI リファレンスには未掲載だがガイドは experimental として現存）: 設定ファイルの `[experimental] stack = true`（または `SUPABASE_EXPERIMENTAL_STACK_ENABLED=1`。旧名 `SUPABASE_EXPERIMENTAL_STACK` は deprecated）を設定すると、`supabase start` / `status` / `stop` が stack コマンドとして動作する。環境変数は設定ファイルより優先され、`SUPABASE_EXPERIMENTAL_STACK_ENABLED=0` で 1 セッションだけ従来コマンドに戻せる
- 上記設定時は `--stack <name>` で名前付きローカルプロジェクトを指定できる。stack 専用コマンドは `supabase stack list` / `supabase stack destroy` / `supabase stack stop --all`
- `supabase stack destroy` は `--stack` を繰り返して複数指定できる（3.8.0 の `-h`。`--stack-id` は 3.3.0 で削除）
- stack モードでは `supabase stop --no-backup` / `--project-id`、`-o` / `--output` は使えない（`--output-format` と `--env` を使う）
- stack コマンドは experimental で、フラグ・出力が変わり得る。CLI の互換性保証の対象外
- 詳細: [複数ローカルプロジェクトの同時実行](../local-dev/running-multiple-local-projects.md)

## ワークフロー例

```bash
# 1. プロジェクト初期化
supabase init

# 2. ローカル環境起動
supabase start

# 3. 開発作業...

# 4. リモートプロジェクトにリンク
supabase link --project-ref <ref>

# 5. リモートからスキーマ取得（v3 は --remote が必要）
supabase db pull --remote

# 6. ローカルで開発・マイグレーション作成

# 7. リモートにマイグレーション適用（非対話実行では --yes も必要）
supabase db push --remote

# 8. 作業終了時に停止
supabase stop
```

## Related

- [ローカル開発概要](../local-dev/overview.md) — ローカル環境
- [db コマンド](./db-commands.md) — スキーマ管理
- [CLI 概要](./overview.md) — インストール・認証
