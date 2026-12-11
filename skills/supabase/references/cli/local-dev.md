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

| サービス名 | 説明 |
|-----------|------|
| `auth` | GoTrue 認証サービス |
| `realtime` | Realtime サービス |
| `storage` | Storage サービス |
| `edge-runtime` | Edge Functions ランタイム |
| `pgadmin-schema-diff` | PgAdmin スキーマ差分 |
| `migra` | マイグレーションツール |
| `studio` | Supabase Studio |
| `imgproxy` | 画像変換プロキシ |
| `inbucket` | メールテスト用サーバー（CLI v3 では config が `[local_smtp]`、URL が `MAILPIT_URL`。`--exclude` に渡すサービス名は公式未確認） |
| `postgrest` | PostgREST API |
| `pgbouncer` | コネクションプーラー |

### 使用例

```bash
# 全サービス起動
supabase start

# Studio を除外して起動
supabase start --exclude studio

# 複数サービスを除外
supabase start --exclude studio,imgproxy,inbucket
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
| `--project-ref <ref>` | プロジェクト参照ID（必須） |
| `--password <password>` | DB パスワード |

### 使用例

```bash
# プロジェクトリンク
supabase link --project-ref abcdefghijklmnop

# パスワード付き
supabase link --project-ref abcdefghijklmnop --password your-db-password

# 環境変数でパスワード指定
export SUPABASE_DB_PASSWORD=your-db-password
supabase link --project-ref abcdefghijklmnop
```

### プロジェクト参照IDの確認方法

- Supabase Dashboard の URL: `https://supabase.com/dashboard/project/<project-ref>`
- または `supabase projects list` コマンドで確認

## Notes

- CLI v3.0.0 の削除・改名（公式リリースノートで確認）: `[inbucket]` / `INBUCKET_URL` / `inbucket.url` は `[local_smtp]` / `MAILPIT_URL` / `mailpit.url`（旧 `[inbucket]` が残る config.toml は v3 で読み込めず `start` / `stop` / `status` / `db` 系が失敗する。`[remotes.<name>.inbucket]` も改名、キーは不変）、`[experimental] orioledb_version` は `[db] orioledb_version`（環境変数は `SUPABASE_DB_ORIOLEDB_VERSION`）、`linkedin` / `slack` プロバイダーは `linkedin_oidc` / `slack_oidc`、関数ディレクトリ内の `import_map.json` は `deno.json` または `functions.<slug>.import_map`。`project_id` 未設定時のローカルコンテナ・ボリューム名はプロジェクトのフォルダー名基準（`supabase stop` してから upgrade するか `project_id` を設定）
- 公式未確認: `supabase start` 出力・`supabase status -o env` の表示ラベル（`Inbucket URL` / `INBUCKET_URL` が v3 で Mailpit 表記になるか）。上の出力例は v2 系のまま
- v3.4.0: `supabase init` は `supabase/config.jsonc`（先頭に `$schema` 行）を生成する。TOML を保つなら `supabase config convert --to toml`。v3.4.0 以降、legacy backend の `supabase start` と opt-in なしの `supabase init` は experimental なローカル stack への案内を表示する（7 日に 1 回、対話端末または coding agent 実行時のみ）。Source: https://github.com/supabase/cli/releases/tag/v3.4.0（取得日 2026-12-10）
- v3.3.0: `stack` 系コマンドの `--stack-id` は削除され `--stack <name or id>` を使う（`db` / `migration` / `inspect` / `storage` / `gen types` / `test db` / `seed buckets` / `functions serve` も `--stack` または `SUPABASE_STACK` を受け付ける）。v3.2.0 で `supabase stack prune`（ディレクトリの無い stack を破棄、`--dry-run` / `--yes`）が追加。公式 CLI リファレンスに stack の記載は無く、npm `supabase@3.6.0` では `experimental.stack.enabled = true` か `SUPABASE_EXPERIMENTAL_STACK_ENABLED=1` が無いと `stack` は未知のサブコマンドになる。リリースノート（Source: https://github.com/supabase/cli/releases/tag/v3.3.0 / v3.2.0、取得日 2026-12-10）由来で、config のキー名は 3.6.0 の実測に従う（本ページ他所の `[experimental] stack = true` は v3.2〜3.4 の記述で未再確認）
- Source: https://github.com/supabase/cli/releases/tag/v3.0.0（取得日 2026-11-14）。`--remote` 等のフラグ変更は https://supabase.com/llms/cli.txt
- `supabase link --project-ref` は v3 公式で引き続き利用可。それ以外のコマンドの `--project-ref` / `--linked` / `--db-url` は deprecated（v4 で削除、`--remote` を使用）。`supabase stop --all` で全ローカルプロジェクトを停止（`--no-backup` 併用で全データ削除）
- 実験的な `supabase stack` コマンド（v3 公式 CLI リファレンスには未掲載だがガイドは experimental として現存）: `config.toml` に `[experimental] stack = true`（または `SUPABASE_EXPERIMENTAL_STACK=1`）を設定すると、`supabase start` / `status` / `stop` が stack コマンドとして動作する。環境変数は設定ファイルより優先され、`SUPABASE_EXPERIMENTAL_STACK=0` で 1 セッションだけ従来コマンドに戻せる
- 上記設定時は `--stack <name>` で名前付きローカルプロジェクトを指定できる。stack 専用コマンドは `supabase stack list` / `supabase stack destroy` / `supabase stack stop --all`
- v2.121.0 以降は `supabase stack destroy` で `--stack-id` を複数回指定でき、確認は 1 回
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
