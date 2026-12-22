# feature 構成別サンプルガイド

fandhe-backend は「最小コア + Cargo feature 駆動プラグイン」で構成される。feature ごとの有効化方法・実行可能なサンプル・動作確認手順・pay-for-what-you-use の検証方法の一覧。

## Signature / Usage

```rust,ignore
// cors: プリフライトを CORS プラグインへ委譲し、実リクエスト応答へヘッダ付与する
let server = Server::new()
    .handler(router)
    .cors(config);

// compression: 条件を満たすレスポンスを gzip 圧縮する
let server = Server::new()
    .handler(router)
    .compression(config);

// static: 静的ファイルを配信する
let server = Server::new().static_files(config);

// webrtc-proxy: シグナリングを別プロセスへ切り出す（MVP 推奨）
let server = Server::new()
    .handler(router)
    .webrtc_proxy(fandhe_backend_plugin_webrtc_proxy::ProxyConfig::default());
```

## Options / Props

| feature | クレート | 動作確認コマンド |
|------|------|-------------|
| websocket | `fandhe-backend-plugin-websocket` | `cargo run --release --example ws_echo -p fandhe-backend-core --features websocket` |
| graphql | `fandhe-backend-plugin-graphql` | `cargo run --release --example graphql_nfr6 -p fandhe-backend-core --features graphql` |
| webrtc-proxy | `fandhe-backend-plugin-webrtc-proxy` | runnable example 未整備（コード断片 + 設計ドキュメント参照） |
| webrtc | `fandhe-backend-plugin-webrtc`（in-process 型） | `cargo build --release --example webrtc_nfr6 -p fandhe-backend-core --features webrtc` |
| tracing | `fandhe-backend-plugin-tracing` | `cargo run --release --example tracing_nfr -p fandhe-backend-core --features tracing` |
| openapi | `fandhe-backend-plugin-openapi`（`gen-cli` feature） | `cargo run -p fandhe-backend-plugin-openapi --bin gen-openapi --features gen-cli` |
| cors | `fandhe-backend-plugin-cors` | `cargo run --example cors_demo -p fandhe-backend-core --features cors` |
| compression | `fandhe-backend-plugin-compression` | `cargo run --example compression_demo -p fandhe-backend-core --features compression` |
| static | `fandhe-backend-plugin-static` | `cargo run --example static_demo -p fandhe-backend-core --features static` |
| hub-wiring | `fandhe-backend-plugin-hub-wiring` | `cargo run --release -p fandhe-backend-plugin-hub-wiring --example hub_service_demo` |
| jwt | `fandhe-backend-plugin-jwt`（core の feature ではなく依存に追加） | `cargo add fandhe-backend-plugin-jwt` |
| csrf | `fandhe-backend-plugin-csrf`（同上） | `cargo add fandhe-backend-plugin-csrf` |

## Notes

- **websocket**: RFC 6455 ハンドシェイク検証・101 応答を `UpgradeHandler` 拡張点経由で提供する。`GET /ws`（既定パス）へ接続するとエコーセッションが確立する。`{name}` 付きパスは `with_path_pattern`。Cookie で認証する場合は `CsrfGate` が `GET` を素通しするため、`with_handshake_check` で `Origin` を検査する
- **graphql**: `POST /graphql` をパスインターセプトし、`async-graphql` で実クエリを実行する。`Server::graphql` にスキーマを登録した場合のみ処理し、未登録時は feature 有効でもフォールスルーする。`Content-Type: application/json` が必須（それ以外・欠落は 415、`variables` はオブジェクトのみで、`null` と省略は可）。ゲートの検証結果は `GraphQlConfig::with_request_data`（v0.7.0）で resolver へ渡せる。別オリジンから呼ぶ場合は、プリフライトのために `Router` にも `POST /graphql` を登録する
- **webrtc-proxy**: WebRTC シグナリングを別プロセスに切り出すプロキシ型。攻撃表面を抑えるため MVP では in-process 型（`webrtc`）よりこちらを推奨する
- **webrtc**: `webrtc-rs` に直接依存する in-process 型。データチャネルはエコー固定（受け取った種類のまま返す）。攻撃表面が大きいため通常は `webrtc-proxy` を推奨する。`POST /rtc/offer` へのシグナリングを扱う
- **tracing**: サンプリング付き可観測性を `Middleware` 拡張点経由で提供する。決定的カウンタ方式のサンプリング + 既定で非同期・バッファ済み I/O（`tracing-appender` の non-blocking writer）により RPS への影響を抑える
- **openapi**: `utoipa::path` 定義から `gen-openapi` CLI で `openapi.json` / `openapi.yaml` を生成し静的埋め込みする。`Server::openapi()` を登録すると `GET` / `HEAD` の両パス（完全一致。クエリ付きは対象外）がフレームワークの見本スキーマ（`ApiDoc`）で配信される。自アプリのスキーマは `Server::openapi_with(doc)`
- **cors**: 配線は 2 点のみ。`Router::options_fallback(...)` でプリフライトを委譲し、`Server::new().handler(router).cors(config)` で実リクエスト応答へのヘッダ付与を有効化する（未登録なら feature 有効でも完全フォールスルー、opt-in）。`CorsConfig::builder()` は許可オリジン完全一致リスト（既定）・`allow_any_origin()`・`allow_credentials`・`allow_headers`・`max_age` 等を提供し、`allow_any_origin()` と `allow_credentials(true)` の併用は `build()` が `Err` を返す（フェイルクローズ）。ゲートの拒否応答には CORS ヘッダが付かない。`JwtGate` / `TenantGate` と併用するとプリフライトも 401 になるため、`exempt_cors_preflight()`（v0.7.0、既定無効）を呼び `options_fallback` を配線する
- **compression**: 配線は 1 点のみ。`Server::new().handler(router).compression(config)` で登録すると、ステータス・`Content-Type`・body サイズ・`Accept-Encoding` の判定基準を満たすレスポンスを gzip 圧縮する（未登録なら feature 有効でも完全フォールスルー、opt-in）。`CompressionConfig::builder()` は `min_size`（既定 1024 バイト）・`compressible_types`（既定 `text/*`・`application/json` 等）を提供する。ストリーミング応答は HTTP/1.1 かつ `compress_streaming`（既定無効）を有効にした場合だけ圧縮する。秘密情報を含みやすいレスポンスは BREACH 類似の情報漏洩リスクがあるため、対象 `Content-Type` から除外することを推奨する
- **static**: 配線は `Server::new().static_files(config)` の 1 点のみ。`StaticFilesConfig::builder(mount, root)` は `root` を構築時に `canonicalize` し、不在・非ディレクトリを `Err` で早期拒否する。パストラバーサル対策は二層防御（I/O 前の字句検証 + `canonicalize` 後の実パスが正規化済み root 配下か確認）で行い、シンボリックリンク経由の脱出も拒否する。先頭が `.` のセグメントは一律拒否し、`.env`・`.git/config` 等の機密ファイルが配信されることを防ぐ。ファイル未検出・検証失敗・サイズ超過（`max_file_bytes`、既定 8 MiB）は一律 404（フェイルクローズ）。ファイル I/O は `tokio::task::spawn_blocking` に閉じる。`HEAD` には `GET` と同じヘッダを本文なしで返す（v0.7.0）
- **hub-wiring**: マルチテナントのテナント境界強制を `RequestGate` 拡張点（`TenantGate`）だけで実現する。JWT 検証は `fandhe-backend-plugin-jwt`（`JwtPolicy` 必須）に委譲される（v0.5.0）
- **tracing の記録項目**: `method`・`path`（クエリを除く）・`status`・`elapsed_ms`。ヘッダ・ボディは記録しない
- **csrf**: 状態を変える要求の送信元を `Sec-Fetch-Site` / `Origin` で検査する `CsrfGate`。送信元を確かめられない要求は `curl` 等も含め 403。認証ゲートと併用するときは先に登録し、`exempt_path` は CSRF 検査だけを飛ばす
- 掲載する example の多くは NFR（性能）計測専用として追加されたものである（doc comment に「計測専用」と明記）。production 配線の書き方は各 example のコードと `../getting-started/minimal-server.md` の `Server` builder 呼び出し例を参照する
- `fandhe-backend-plugin-jwt` / `fandhe-backend-plugin-csrf`（v0.5.0 で追加）は `examples/with-*` に standalone サンプルがない。`fandhe-backend-plugin-jwt` の `examples/jwt_gate_server.rs` は NFR-6 計測専用サーバであり、配線の参考用サンプルではない
- `crates/core/examples/*` は最小 example。独立プロジェクトとして `cargo run` できる standalone 版（`with-<feature>` 命名）は `examples/` に、複数 feature を同時配線した実運用形の雛形は `templates/app/` にある
- pay-for-what-you-use の検証は各 feature を無効化した状態で当該プラグインの依存が依存グラフから完全に消えることで確認する: `cargo tree -p fandhe-backend-core`（feature なし） / `cargo tree -p fandhe-backend-core --features websocket`（feature あり）
- Source: https://github.com/Fandhe-AI/fandhe-backend/blob/285983d2d/docs/guide/feature-samples.md （v0.8.1、2026-12-22 取得）

## Related

- [tutorial](./tutorial.md)
- [extension-points](./extension-points.md)
