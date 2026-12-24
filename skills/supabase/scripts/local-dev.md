# Local Development

ローカル Supabase 環境の起動・停止・管理。

## プロジェクトの初期化

```sh
supabase init
```

`supabase/` ディレクトリと `config.jsonc` を生成する（v3.4.0 以降。それ以前、および `--to toml` で変換した場合は `config.toml`）。

## IDE 設定を対話的に構成して初期化（CLI 3.6.0）

```sh
supabase init --interactive
```

CLI 3.8.0 の `supabase init -h` に `--with-vscode-settings` / `--with-intellij-settings` は無い（v2 系のフラグ）。`init` は v3.4.0 から `supabase/config.jsonc` を生成する。

## config.toml を維持して初期化

```sh
supabase init && supabase config convert --to toml
```

## ローカル環境の起動

```sh
supabase start
```

Docker を使用して全サービスを起動する。初回はイメージのダウンロードに時間がかかる。

## 信頼できないネットワークでの起動

```sh
docker network create -o 'com.docker.network.bridge.host_binding_ipv4=127.0.0.1' local-network
npx supabase start --network-id local-network
```

公共ネットワーク等に接続している場合、127.0.0.1 にバインドした Docker ネットワークを作成してから起動する。ローカル環境を外部へ公開しないこと。

## 特定サービスを除外して起動

```sh
supabase start --exclude studio,imgproxy,mailpit
```

除外可能なサービス（stack 無効時）: `gotrue`, `realtime`, `storage-api`, `imgproxy`, `kong`, `mailpit`, `postgrest`, `postgres-meta`, `studio`, `edge-runtime`, `logflare`, `vector`, `supavisor`。stack 有効時の名前は `rest`, `auth`, `realtime`, `storage`, `functions`, `studio`, `mail`, `analytics`, `pooler`。

## 実験的 stack コマンドの有効化（config.toml）

```toml
[experimental.stack]
enabled = true
```

`supabase/config.toml` に `[experimental.stack]` テーブルとして追加する。既存の `[experimental]` テーブルの途中には貼らず、そのキーがすべて終わった後に置く。旧形式の `stack = true` があれば削除する。stack コマンドは experimental でフラグ・出力が変わり得る（CLI v2.119.0 以降）。

## 実験的 stack コマンドの有効化（環境変数）

```sh
export SUPABASE_EXPERIMENTAL_STACK_ENABLED=1
```

`config.toml` が無いディレクトリではこちらを使う。環境変数が config より優先される。旧名 `SUPABASE_EXPERIMENTAL_STACK` は deprecated。`SUPABASE_EXPERIMENTAL_STACK_ENABLED=0` で 1 セッションのみ無効化できる。

## stack コマンドの確認

```sh
supabase stack --help
```

## 名前付きローカルプロジェクトの停止

```sh
supabase stop --stack test
```

stack 有効時のみ。`--stack <name>` で起動したローカルプロジェクトを対象にする。

## 全ローカルプロジェクトの停止

```sh
supabase stack stop --all
```

## ローカルプロジェクトの破棄

> **警告**: `supabase stack destroy` はバックアップを取らず、データを完全に削除する。復旧不可。

```sh
supabase stack destroy --stack test --yes
```

`--yes` で確認プロンプトを省略する。

## ローカル環境の停止

```sh
supabase stop
```

## 停止とデータの扱い

`supabase stop` は既定でデータを残し、次回の `supabase start` で使える。stack 有効時は `--no-backup` / `--project-id` が使えず、データ削除は `supabase stack destroy` を使う。

## 状態と接続情報の確認

```sh
supabase status
```

## 環境変数形式で接続情報を出力

```sh
supabase status -o env > .env.local
```

## JSON 形式で接続情報を出力

```sh
supabase status -o json
```

## リモートプロジェクトへのリンク

```sh
supabase link --project-ref <project-ref>
```

`<project-ref>` は Supabase Dashboard の URL または `supabase projects list` で確認できる。

## 環境変数でパスワードを指定してリンク

`link --password` は deprecated で無視される。

```sh
export SUPABASE_DB_PASSWORD=<db-password>
supabase link --project-ref <project-ref>
```

## テレメトリの無効化

```sh
supabase telemetry disable
```

## テレメトリの状態確認

```sh
supabase telemetry status
```
