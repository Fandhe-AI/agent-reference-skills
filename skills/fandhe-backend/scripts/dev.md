# dev

fandhe-backend を組み込んだアプリのビルド・実行・検証コマンド集。

## 最小サーバーを起動する

```sh
cargo run
```

[`最小サーバ例`](../references/getting-started/minimal-server.md) の最小構成（`Server` + `Router`）を組み込んだアプリを起動する。別ターミナルから `curl` で疎通確認する。

```sh
curl -v http://127.0.0.1:3000/            # 200 応答
curl -v http://127.0.0.1:3000/health      # 200 応答
```

## standalone サンプルをそのまま実行する

`examples/with-<feature>/`（1 サンプル = 1 機能）・`templates/app/`（複数 feature 組み合わせ）は独立プロジェクトとしてコピーしてそのまま実行できる。fandhe-backend リポジトリ自体のクローンは不要。

```sh
cargo run
```

コピー後は `Cargo.toml` の依存から `path = ...` を外し、`version = "0.8.1"` のみの crates.io 版参照に切り替える。

## feature 別サンプルを実行する（fandhe-backend 本体クローン内）

```sh
# websocket
cargo run --release --example ws_echo -p fandhe-backend-core --features websocket

# websocket（NFR-6 計測専用、minimal.rs との RPS/レイテンシ比較用）
cargo run --release --example ws_nfr6 -p fandhe-backend-core --features websocket

# graphql
cargo run --release --example graphql_nfr6 -p fandhe-backend-core --features graphql

# graphql（認証ゲートの結果を resolver で読む。待受は 3006、v0.7.0 で追加）
cargo run --example graphql_auth -p fandhe-backend-core --features graphql

# openapi（NFR-6 計測専用、v0.7.0 で追加）
cargo run --release --example openapi_nfr6 -p fandhe-backend-core --features openapi

# unstable-per-core（実験 feature。semver 対象外で Linux のみ動作。専有機受入計測用、v0.7.0 で追加）
cargo run --release --example per_core_accept -p fandhe-backend-core --features unstable-per-core

# webrtc（in-process、攻撃表面が大きいため通常は webrtc-proxy を推奨）
cargo build --release --example webrtc_nfr6 -p fandhe-backend-core --features webrtc

# tracing
cargo run --release --example tracing_nfr -p fandhe-backend-core --features tracing

# cors
cargo run --example cors_demo -p fandhe-backend-core --features cors

# compression
cargo run --example compression_demo -p fandhe-backend-core --features compression

# static
cargo run --example static_demo -p fandhe-backend-core --features static

# openapi（Server::openapi() によるフレームワーク固定スキーマ配信。GET /openapi.json, /openapi.yaml）
cargo run --example openapi_endpoints -p fandhe-backend-core --features openapi

# openapi（Server::openapi_with(doc) による利用者アプリ独自スキーマ配信）
cargo run --example openapi_custom_doc -p fandhe-backend-core --features openapi

# hub-wiring
cargo run --release -p fandhe-backend-plugin-hub-wiring --example hub_service_demo

# jwt（NFR-6 計測専用の JWT ゲートサーバ。ビルドのみ）
cargo build --release -p fandhe-backend-plugin-jwt --example jwt_gate_server
```

`crates/core/examples/*` は最小 example。`fandhe-backend-plugin-hub-wiring` / `fandhe-backend-plugin-jwt` は `fandhe-backend-core` の feature ではなく独立クレートであり、直接依存として利用する。`openapi_endpoints` は `Cargo.toml` 上 `required-features` の指定がなく feature 無しでもコンパイル・起動できるが（`#[cfg(feature = "openapi")]` が `Server::openapi()` 呼び出し1行のみを覆う）、`GET /openapi.json` を含む本来の動作確認には `--features openapi` を付ける。

`jwt_gate_server` は NFR-6 ベンチ専用で、`tests/fixtures` のテスト専用鍵（本番使用禁止）と `FANDHE_BACKEND_JWT_BENCH_*` 環境変数（`ALG` / `TOKEN_FILE` / `ADDR`）を使う。既定の待受は `127.0.0.1:3103`。

## feature 不要のサンプルを実行する（fandhe-backend 本体クローン内）

```sh
# NFR-1 性能ベンチのベースライン（ws_nfr6 / graphql_nfr6 / core-bench の比較対象）
cargo run --release --example minimal -p fandhe-backend-core

# graceful shutdown（BoundServer::run_until + tokio::signal::ctrl_c の利用例）
cargo run --example graceful_shutdown -p fandhe-backend-core

# Cloud Run 向けの最小構成（0.0.0.0 で待ち受け、PORT 既定 8080。TLS 終端の背後が前提。v0.7.0 で追加）
PORT=8081 cargo run --example cloud_run -p fandhe-backend-core

# async ハンドラ（Router::route_async / route_param_async による最小 todo API）
cargo run --example todo_async -p fandhe-backend-core

# 性能受け入れ計測用サーバ（axum-ref と機能等価な計測対象バイナリ）
cargo run --release --example core-bench -p fandhe-backend-core
```

`Cargo.toml` の `[[example]]` に `required-features` の指定がない example 群。ビルド用の追加 `--features` は不要（`graceful_shutdown` が使う `tokio::signal::ctrl_c` は dev-dependencies 側で `signal` feature が既定有効）。

## OpenAPI ドキュメントを再生成する

```sh
cargo run -p fandhe-backend-plugin-openapi --bin gen-openapi --features gen-cli
```

> **警告**: 実行すると `crates/plugin-openapi/openapi.json` / `openapi.yaml` がコミット済みの内容ごと上書きされる。

`Server::openapi()` を登録すると `GET /openapi.json` と `GET /openapi.yaml` が同一スキーマ源から配信される。

## ビルド・テストを実行する（fandhe-backend 本体クローン内）

```sh
# コアクレートのビルド確認
cargo build -p fandhe-backend-core

# クレート単体の doc test のみ
cargo test --doc -p fandhe-backend-core
```

## 依存グラフを確認する（pay-for-what-you-use の検証）

```sh
# 既定（feature なし）構成で plugin-* 依存が一切出ないことを確認する
cargo tree -p fandhe-backend-core

# 個別 feature を有効化した場合のみ対応する依存が現れることを確認する
cargo tree -p fandhe-backend-core --features websocket
```

## ドキュメントを生成して開く

```sh
cargo doc --open -p fandhe-backend-core
```
