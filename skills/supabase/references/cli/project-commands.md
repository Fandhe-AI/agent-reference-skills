# Supabase CLI: プロジェクト・その他コマンド

## Signature / Usage

```bash
supabase <command> [flags]
```

各コマンドは以下の節に記載する。

## プロジェクト管理

### supabase projects list

プロジェクト一覧を表示する。

```bash
supabase projects list
```

#### 出力例

```
    ORG ID      │     REF      │       NAME        │   REGION    │  CREATED AT (UTC)
────────────────┼──────────────┼───────────────────┼─────────────┼──────────────────────
 org-id-uuid    │ abcdefghijkl │ My Production App │ ap-northeast-1 │ 2024-01-01 00:00:00
 org-id-uuid    │ mnopqrstuvwx │ Staging App       │ ap-northeast-1 │ 2024-02-01 00:00:00
```

### supabase projects create

新しいプロジェクトを作成する。

```bash
supabase projects create <name>
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--org-id <id>` | 組織ID（必須） |
| `--region <region>` | リージョン（必須） |
| `--db-password <password>` | DB パスワード |
| `--size <size>` | インスタンスサイズ（`micro`, `small`, `medium`, `large` など） |
| `--high-availability` | High availability を有効化 |
| `--yes` | 確認を承認（CLI v3。非対話・JSON・agent 実行では必須。create は既定 Yes） |

#### 使用例

```bash
supabase projects create "My New App" \
  --org-id org-id-uuid \
  --region ap-northeast-1 \
  --db-password secure-password
```

### supabase projects delete

プロジェクトを削除する。

```bash
supabase projects delete <ref>
```

削除は取り消せないため、対象の ref を確かめてから実行する。CLI v3 では確認プロンプトの既定が No。非対話・JSON・agent 実行では `--yes` が必須。

### supabase projects api-keys

プロジェクトの API キーを表示する。

```bash
supabase projects api-keys --remote=<ref>
```

対象は既定でリンク済みプロジェクト。`--reveal` は secret API key を全文表示するため、CI ログなど共有される出力では使わない。

#### 出力例

```
   NAME    │                          API KEY
───────────┼──────────────────────────────────────────────────
 anon      │ eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
 service_role │ eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### supabase bootstrap

Bootstrap a Supabase project from a starter template.

```bash
supabase bootstrap [template] [flags]
```

## カスタムドメイン

### supabase domains

Manage custom domain names for Supabase projects. Use of custom domains and vanity subdomains is mutually exclusive.

```bash
# Activate the custom hostname for a project
supabase domains activate

# Create a custom hostname（CNAME レコードが Supabase プロジェクトのサブドメインを指している前提）
supabase domains create [flags]

# Get the current custom hostname config
supabase domains get

# Re-verify the custom hostname config for your project
supabase domains reverify

# Deletes the custom hostname config for your project
supabase domains delete
```

- `activate` は project が custom hostname で応答するよう再構成する。有効化後、third-party auth provider は Supabase 提供のサブドメインでは動作しなくなる（公式: Prepare to activate your domain を参照）

## Postgres 設定

### supabase postgres-config

Manage Postgres database config.

```bash
# Get the current Postgres database config overrides
supabase postgres-config get

# Update Postgres database config
supabase postgres-config update [flags]

# Delete specific Postgres database config overrides
supabase postgres-config delete [flags]
```

- `update`: Overriding the default Postgres config could result in unstable database behavior. Custom configuration also overrides the optimizations generated based on the compute add-ons in use.
- `delete`: Delete specific config overrides, reverting them to their default values.

## サービスバージョン

### supabase services

Show versions of all Supabase services.

```bash
supabase services
```

## シェル補完

### supabase completion

Generate the autocompletion script for the specified shell. 対応 shell: `zsh` / `bash` / `fish` / `powershell`。

```bash
supabase completion zsh [flags]
supabase completion powershell [flags]
supabase completion fish [flags]
supabase completion bash
```

```bash
# 現在のシェルセッションで有効化（zsh）
source <(supabase completion zsh)

# 毎回のセッションで有効化（zsh、1 回実行）
supabase completion zsh > "${fpath[1]}/_supabase"
```

## 組織管理

### supabase orgs list

組織一覧を表示する。

```bash
supabase orgs list
```

### supabase orgs create

新しい組織を作成する。

```bash
supabase orgs create <name>
```

## シークレット管理

### supabase secrets list

プロジェクトのシークレット一覧を表示する。

```bash
supabase secrets list
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--project-ref <ref>` | プロジェクト参照ID。v3 で deprecated（v4 で削除）、`--remote` を使用 |

### supabase secrets set

シークレットを設定する。

```bash
supabase secrets set <NAME>=<VALUE> [NAME2=VALUE2 ...]
```

#### 使用例

```bash
# 単一シークレット設定
supabase secrets set MY_API_KEY=sk-1234567890

# 複数シークレット設定
supabase secrets set STRIPE_KEY=sk_live_... SENDGRID_KEY=SG....

# .env ファイルから読み込み
supabase secrets set --env-file .env.production
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--env-file <path>` | .env ファイルからシークレットを読み込み |
| `--yes` | ホスト変更の確認を承認（CLI v3。非対話・JSON・agent 実行では必須） |
| `--remote[=<ref\|branch>]` | 対象プロジェクト（既定はリンク済み） |

### supabase secrets unset

シークレットを削除する。

```bash
supabase secrets unset [<NAME> ...]
```

#### 使用例

```bash
supabase secrets unset MY_API_KEY OLD_SECRET
```

#### フラグ（CLI v3）

| フラグ | 説明 |
|-------|------|
| `--yes` | ホスト変更の確認を承認（非対話・JSON・agent 実行では必須） |
| `--dry-run` | 削除せず対象を表示 |
| `--all` | `SUPABASE_` 以外の全シークレットを削除。名前を指定しない場合は必須。`--dry-run` で対象を確かめてから使う |
| `--remote[=<ref\|branch>]` | 対象プロジェクト（既定はリンク済み） |

## ログイン

### supabase login

Supabase にログインする。

```bash
supabase login
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--token <token>` | アクセストークンを直接指定 |
| `--name <name>` | トークン名（新規生成時） |

#### 使用例

```bash
# ブラウザ経由でログイン
supabase login

# トークン直接指定
supabase login --token sbp_1234567890abcdef
```

## Storage 管理

`storage` コマンドはローカルが既定。リンク済みプロジェクトは `--remote`、別のプロジェクトは `--remote=<ref|branch>` を付ける（非対話の書き込みは `--yes` も必要）。

### supabase storage cp

ファイルをコピー（アップロード/ダウンロード）する。

```bash
supabase storage cp <source> <destination>
```

#### 使用例

```bash
# ローカルからリモートにアップロード
supabase storage cp ./local-file.png ss:///bucket-name/path/file.png --remote

# リモートからローカルにダウンロード
supabase storage cp ss:///bucket-name/path/file.png ./local-file.png --remote

# ディレクトリごとアップロード（再帰的）
supabase storage cp -r ./local-dir ss:///bucket-name/path/ --remote
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `-r, --recursive` | ディレクトリを再帰的にコピー |
| `--remote[=<ref\|branch>]` | リモートの Storage を対象にする |

### supabase storage ls

Storage のファイル一覧を表示する。

```bash
supabase storage ls ss:///bucket-name/path/
```

#### 使用例

```bash
# バケット一覧
supabase storage ls

# バケット内のファイル一覧
supabase storage ls ss:///avatars/

# サブディレクトリの一覧
supabase storage ls ss:///avatars/public/
```

### supabase storage mv

ファイルを移動/リネームする。

```bash
supabase storage mv ss:///bucket/old-path.png ss:///bucket/new-path.png
```

### supabase storage rm

ファイルを削除する。

```bash
supabase storage rm ss:///bucket-name/path/file.png
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `-r, --recursive` | ディレクトリを再帰的に削除 |

#### 使用例

```bash
# 単一ファイル削除
supabase storage rm ss:///avatars/old-avatar.png

# ディレクトリごと削除
supabase storage rm -r ss:///avatars/temp/
```

## テスト

### supabase test db

pgTAP を使用してデータベーステストを実行する。

```bash
supabase test db [path] [flags]
```

テストファイルは `supabase/tests/` ディレクトリに配置する。

#### フラグ

| フラグ | 説明 |
|-------|------|
| `-j, --jobs <n>` | 並列に実行するテストファイルの最大数（CLI v3.6.0）。独立したテストファイルにのみ使う。同じ DB オブジェクトを変更する・フィクスチャ行を共有する・先に setup ファイルが要るファイルは並列実行で失敗し得る |
| `--remote` | リモートデータベースに対してテスト実行（CLI v3。ローカルが既定） |
| `--db-url <string>` | 接続文字列で特定のデータベースをテスト。v3 で deprecated（v4 で削除）、`--remote=<url>` を使用 |
| `--linked` | リンクされたプロジェクトに対してテスト実行。v3 で deprecated（v4 で削除）、`--remote` を使用 |
| `--local` | ローカルデータベースに対してテスト実行。v3 で deprecated（v4 で削除）、ローカルが既定 |

#### テストファイル例

```sql
-- supabase/tests/users_test.sql
BEGIN;
SELECT plan(2);

SELECT has_table('public', 'users', 'users table exists');
SELECT has_column('public', 'users', 'email', 'email column exists');

SELECT * FROM finish();
ROLLBACK;
```

### supabase test new

新しいテストファイルをボイラープレート付きで作成する。

```bash
supabase test new <name> [flags]
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `-t, --template <pgtap>` | テストフレームワークのテンプレート指定 |

## ブランチ管理

### supabase branches create

リンクされたプロジェクトのプレビューブランチを作成する。

```bash
supabase branches create [name] [flags]
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--region <region>` | ブランチのリージョン |
| `--size <size>` | インスタンスサイズ |
| `--with-data` | メインプロジェクトのデータを引き継ぐ |
| `--persistent` | 永続的なブランチとして作成 |
| `--notify-url <url>` | ブランチ作成完了通知先 URL |
| `--remote[=<ref>]` | 対象プロジェクト（既定はリンク済み） |

### supabase branches list

プレビューブランチ一覧を表示する。

```bash
supabase branches list [--remote=<ref>]
```

### supabase branches get

指定ブランチの詳細（接続情報等）を取得する。

```bash
supabase branches get [name] [--remote=<ref>]
```

### supabase branches update

プレビューブランチを更新する。

```bash
supabase branches update [name] [flags]
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--git-branch <branch>` | 関連付ける Git ブランチ名 |
| `--name <name>` | ブランチ名の変更 |
| `--status <status>` | deprecated。指定しても無視される（3.8.0 以降）。スクリプトから外す |
| `--persistent` | 永続ブランチへの切り替え |

### supabase branches pause

プレビューブランチを一時停止する。

```bash
supabase branches pause [name] [--remote=<ref>]
```

### supabase branches unpause

一時停止中のプレビューブランチを再開する。

```bash
supabase branches unpause [name] [--remote=<ref>]
```

### supabase branches delete

プレビューブランチを削除する。

```bash
supabase branches delete [name] [--remote=<ref>]
```

## シード

### supabase seed buckets

`supabase/config.toml` の設定に基づいてストレージバケットをシードする。

```bash
supabase seed buckets [flags]
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--remote[=<ref\|branch>]` | リモートを対象にする（ローカルが既定） |
| `--linked` | リンクされたプロジェクトにシード。v3 で deprecated（v4 で削除）、`--remote` を使用 |
| `--local` | ローカルデータベースにシード。v3 で deprecated（v4 で削除）、ローカルが既定 |

## 設定管理

### supabase config push

ローカルの `supabase/config.toml` の設定をリンクされたリモートプロジェクトに反映する。

```bash
supabase config push [flags]
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--project-ref <ref>` | プロジェクト参照ID。v3 で deprecated（v4 で削除）、`--remote` を使用 |

### supabase config validate

設定ファイル（`config.toml` / `config.json` / `config.jsonc`）の構文エラー・未知 / 削除済みキー・不正な値を検査し、問題を行番号付きで全件報告する。ファイルは変更せず Supabase API にも接続しない。エラーがあれば exit 1。

```bash
supabase config validate [flags]
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--resolve-env` | シェルと `.env` を読み、`env()` 参照が供給する値も検査する。指定しなければ `env()` の値は未検査 |

#### 使用例

```bash
# 別ディレクトリのプロジェクトを検査
supabase config validate --workdir path/to/project

# スクリプト・agent 向けに JSON で出力
supabase config validate --output-format json
```

### supabase config convert

`supabase/config.toml` を `supabase/config.jsonc` に変換する（コメント保持、元ファイルは `config.toml.bak` へ退避）。`--to toml` で逆変換（JSON 側は `.bak` へ退避）。プロジェクトの全員が CLI 3.1.0 以降を使う必要がある（旧 CLI は `config.jsonc` を無視して既定値で動く）。

```bash
supabase config convert [flags]
```

#### フラグ

| フラグ | 説明 |
|-------|------|
| `--dry-run` | 変換結果を標準出力に出力し、ファイルは書かない |
| `--to <json\|toml>` | `json` は `config.jsonc` を、`toml` は `config.toml` を書く（既定 `json`） |
| `--reason <choice>` | TOML に戻す理由（`editor` / `third-party-tool` / `older-cli` / `ci-or-deploy` / `ai-agent` / `preference` / `other`）。利用統計にのみ使われる |

#### 使用例

```bash
# 変換結果のプレビュー
supabase config convert --dry-run

# config.jsonc を config.toml に戻す
supabase config convert --to toml
```

#### Notes

- `config diff` / `config pull` も存在する（リモートとの差分表示 / 設定の取り込み。いずれも remote only）。`supabase init` は v3.4.0 から `config.toml` ではなく `config.jsonc` を生成する。既存プロジェクトは変更されず、CLI / Branching はどちらの形式も読む。`config.toml` 固定のツール・CI は `config.jsonc` / `config.json` も見るよう更新する
- Source: https://supabase.com/llms/cli.txt（取得日 2026-12-10）。フラグは npm `supabase@3.6.0` の `config validate -h` / `config convert -h` で確認。`init` の挙動は https://github.com/supabase/cli/releases/tag/v3.4.0

## SSO

### supabase sso

SAML SSO プロバイダの管理。

```bash
# SSO プロバイダ一覧
supabase sso list

# SSO プロバイダ追加
supabase sso add --type saml --metadata-url <url> --domains <domain>

# SAML の entity ID / metadata URL / ACS URL をこのプロバイダ専用にする（create のみ。sso update は不可）
supabase sso add --type saml --metadata-url <url> --domains <domain> --dedicated-scope

# SSO プロバイダ更新
supabase sso update <provider-id> --domains <domain>

# SSO プロバイダ削除
supabase sso remove <provider-id>

# SSO プロバイダ情報表示
supabase sso show <provider-id>
```

## ネットワーク管理

### supabase network-bans

```bash
# バンされた IP 一覧
supabase network-bans get

# IP バン解除
supabase network-bans remove --db-unban-ip <ip>
```

### supabase network-restrictions

```bash
# ネットワーク制限取得
supabase network-restrictions get

# ネットワーク制限更新
supabase network-restrictions update --db-allow-cidr <cidr> [--db-allow-cidr <cidr2>]
```

#### 使用例

```bash
# 特定 IP のみ許可
supabase network-restrictions update \
  --db-allow-cidr 203.0.113.0/24 \
  --db-allow-cidr 198.51.100.10/32

# 全 IP 許可（制限解除）
supabase network-restrictions update --db-allow-cidr 0.0.0.0/0
```

### supabase ssl-enforcement

```bash
# SSL 強制設定取得
supabase ssl-enforcement get

# SSL 強制有効化
supabase ssl-enforcement update --enable-db-ssl-enforcement

# SSL 強制無効化
supabase ssl-enforcement update --disable-db-ssl-enforcement
```

## Vanity Subdomain

### supabase vanity-subdomains

```bash
# 現在の Vanity Subdomain 取得
supabase vanity-subdomains get

# 利用可能性チェック
supabase vanity-subdomains check-availability --desired-subdomain <name>

# Vanity Subdomain 有効化
supabase vanity-subdomains activate --desired-subdomain <name>

# Vanity Subdomain 削除
supabase vanity-subdomains delete
```

## SQL スニペット

### supabase snippets

Dashboard で保存した SQL スニペットを管理する。

```bash
# スニペット一覧
supabase snippets list

# スニペット詳細表示
supabase snippets download <snippet-id>
```

## Notes

- `storage ls` / `cp` / `mv` / `rm` と `seed buckets` はローカルが既定。リモートは `--remote`（`--remote=<ref|branch>`）。ホストを変える操作は非対話では `--yes` が必要
- `projects delete` / `api-keys` / `secrets unset` / `branches update` のフラグは `supabase@3.8.0` の `-h` で照合した（取得日 2026-12-24）。Source: https://github.com/supabase/cli/releases/tag/v3.8.0
- Source: https://github.com/supabase/cli/releases/tag/v3.6.0（`test db --jobs`）、https://github.com/supabase/cli/releases/tag/v3.3.0（`sso add --dedicated-scope`）。取得日 2026-12-10。フラグは npm `supabase@3.6.0` の `test db -h` / `sso add -h` で確認

## Related

- [Management API プロジェクト](../management-api/projects.md) — API でのプロジェクト管理
- [Management API シークレット](../management-api/secrets.md) — API でのシークレット管理
- [CLI 概要](./overview.md) — CLI 基本設定
