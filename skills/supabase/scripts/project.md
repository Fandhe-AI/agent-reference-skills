# Project

プロジェクト・組織・シークレット・Storage の管理コマンド。

## ログイン（ブラウザ経由）

```sh
supabase login
```

## ログイン（アクセストークン直接指定）

```sh
supabase login --token <access-token>
```

## 環境変数でアクセストークンを設定

```sh
export SUPABASE_ACCESS_TOKEN=<access-token>
```

## プロジェクト一覧の表示

```sh
supabase projects list
```

## プロジェクトの作成

```sh
supabase projects create "<project-name>" \
  --org-id <org-id> \
  --region <region> \
  --db-password <db-password>
```

## プロジェクトの API キー確認

```sh
supabase projects api-keys --remote=<project-ref>
```

## プロジェクトの削除

```sh
supabase projects delete <project-ref>
```

> **警告**: プロジェクトが完全に削除される。この操作は元に戻せない。

## 組織一覧の表示

```sh
supabase orgs list
```

## 組織の作成

```sh
supabase orgs create "<org-name>"
```

## シークレットの一覧表示

```sh
supabase secrets list
```

## シークレットの設定

```sh
supabase secrets set <NAME>=<VALUE>
```

## 複数シークレットの設定

```sh
supabase secrets set STRIPE_KEY=sk_live_... SENDGRID_KEY=SG....
```

## .env ファイルからシークレットを読み込んで設定

```sh
supabase secrets set --env-file .env.production
```

## シークレットの削除

```sh
supabase secrets unset <NAME>
```

## 全シークレットの削除対象を確認

```sh
supabase secrets unset --all --dry-run
```

名前を指定しない削除には `--all` が必須（`SUPABASE_` 以外の全件）。

## Storage ファイル一覧の表示

`storage` コマンドはローカルが既定。リモートを対象にするときは末尾に `--remote`（または `--remote=<project-ref>`）を付け、非対話の書き込みでは `--yes` も要る。

```sh
supabase storage ls ss:///<bucket-name>/
```

## Storage へのファイルアップロード

```sh
supabase storage cp ./local-file.png ss:///<bucket-name>/path/file.png
```

## Storage ディレクトリの再帰的アップロード

```sh
supabase storage cp -r ./local-dir ss:///<bucket-name>/path/
```

## Storage からのファイルダウンロード

```sh
supabase storage cp ss:///<bucket-name>/path/file.png ./local-file.png
```

## Storage ファイルの移動/リネーム

```sh
supabase storage mv ss:///<bucket>/old-path.png ss:///<bucket>/new-path.png
```

## Storage ファイルの削除

```sh
supabase storage rm ss:///<bucket-name>/path/file.png
```

> **警告**: Storage オブジェクトが即時削除される。この操作は元に戻せない。

## Storage ディレクトリの再帰的削除

```sh
supabase storage rm -r ss:///<bucket-name>/path/
```

> **警告**: 指定ディレクトリ以下の全オブジェクトが削除される。この操作は元に戻せない。

## config ファイルの検査（CLI 3.2.0 以降）

```sh
supabase config validate --output-format json
```

## config.toml を config.jsonc に変換（プレビュー）

```sh
supabase config convert --dry-run
```
