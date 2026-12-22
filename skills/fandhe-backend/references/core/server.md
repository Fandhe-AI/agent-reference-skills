# Server

4 拡張点（`Middleware` / `RequestGate` / `UpgradeHandler` / `Interceptor`）・既定 `Handler` を登録するビルダー。`bind` するまでは可変（`self` 消費チェーン）で、`bind` 後は `Arc<Server>` として複数コネクションタスクから共有参照される。

## Signature / Usage

```rust
use fandhe_backend_core::Server;
use fandhe_backend_http::response::Response;
use fandhe_backend_routes::Router;

let router = Router::new().route("GET", "/", |_head, _body| {
    Response::new(200, b"hello\n".to_vec())
});

let server = Server::new().handler(router);
let bound = server.bind("127.0.0.1:3000").await?;
bound.run().await
```

## Options / Props

`Server` のビルダーメソッド（`limits` / `bind` / `bind_per_core` 以外は `self` を消費して返す）。DoS 上限・タイムアウト系は [Server Limits](./server-limits.md) にまとめる。

| Name | Type | Description |
|------|------|-------------|
| `new()` | `-> Self` | 拡張点・ハンドラを 1 件も持たない空の `Server` を作る |
| `limits()` | `&self -> ServerLimits`（v0.7.0 で追加） | 現在有効な上限値の読み取り |
| `middleware(m)` | `impl Middleware + 'static` | `Middleware` を登録（登録順に `on_request` / `on_response_with_status` 呼び出し） |
| `gate(g)` | `impl RequestGate + 'static` | `RequestGate` を登録（登録順評価、最初の `Reject` を優先） |
| `upgrade_handler(h)` | `impl UpgradeHandler + 'static` | `UpgradeHandler` を登録（登録順に `matches` 評価） |
| `interceptor(i)` | `impl Interceptor + 'static`（v0.2.0 で追加） | `Interceptor` を登録（登録順に `intercept` / `map_response` 評価） |
| `handler(h)` | `impl Handler + 'static` | 既定ハンドラを登録（未登録時は 404） |
| `diagnostics(sink)` | `impl Diagnostics`（v0.4.2 で追加、既定 `StderrDiagnostics`） | 実行時診断の送信先を差し替える。複数回呼ぶと最後の登録が有効 |
| `bind(addr)` | `async fn(impl ToSocketAddrs) -> io::Result<BoundServer>` | TCP リスナーをバインドし `BoundServer` を返す |
| `bind_per_core(addr, config)` | `-> io::Result<PerCoreServer>`（v0.7.0 で追加、feature `unstable-per-core`） | 実験の N ワーカ起動。[Per-core](./per-core.md) |

feature 限定の登録メソッド（`webrtc_proxy` / `webrtc` / `websocket` / `graphql` / `openapi` / `openapi_with` / `cors` / `compression` / `static_files` / `tracing`）の Config 型は plugins の各ページを参照。

## Notes

- クレート直下の公開 API には `handle_connection` / `handle_connection_with_peer_addr` / `version()` もある。`handle_connection_with_peer_addr(server, stream, peer_addr)`（v0.3.0 で追加）はカスタム accept ループから実 peer address を注入する経路。渡す `stream` は書き込みを溜めるラッパー（TLS 等）でもよい（v0.7.3 で応答ごとに flush するようになった）
- `Handler` は非対称設計: 4 拡張点は同期のままだが `Handler::handle` は async
- `fandhe_backend_routes::Router` は `impl Handler for Router` により `.handler(router)` へそのまま登録できる
- `diagnostics(sink)` の `report` は同期的に呼ばれるためブロッキング I/O を行ってはならない。詳細は [Diagnostics](./diagnostics.md)
- `openapi()` / `openapi_with` 登録時は `GET` / `HEAD` の `/openapi.json`・`/openapi.yaml`（パス完全一致）を `Handler` より先に応答する（`HEAD` は v0.8.0 から）
- `compression` 登録時のストリーミング応答は、HTTP/1.1 かつ設定の `compress_streaming`（既定無効）が有効な場合だけ圧縮する
- 応答には `Date` ヘッダ（IMF-fixdate）が付く（v0.7.0 で追加。1xx には付けない。利用者が設定した値を優先）
- 最終応答に使えないステータス（200〜999 以外）は空の 500 に変わり、`DiagnosticEvent::NonFinalResponseStatus` が出る
- tokio の下限は 1.51（v0.7.0）
- Migration (v0.6 → v0.7): 1xx を最終応答として返すと 500 になる（999 超は v0.7.3 から）。`HEAD` は `GET` のハンドラへ委譲される（[Router](../routes/router.md)）。listen backlog の既定は 128 → 1024。`run` / `run_until` の accept ループは worker タスクで回るため、呼び出し側の `task_local!` / tracing span は診断シンクへ引き継がれない
- Migration (v0.7 → v0.8): 本文の読み取り期限切れは無応答の切断ではなく 408 + `Connection: close`。`Expect: 100-continue` には `100 Continue` を返す。`openapi` 登録時の `HEAD /openapi.json`・`/openapi.yaml` は自作の `HEAD` ルートより先に応答する。`run` / `run_until` 呼び出し前の `rebind` は `Err`（[RebindHandle](./rebind-handle.md)）
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/server.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Server Limits](./server-limits.md)
- [BoundServer](./bound-server.md)
- [Per-core](./per-core.md)
- [Diagnostics](./diagnostics.md)
- [Handler](./handler.md)
- [Middleware](./middleware.md)
- [RequestGate](./request-gate.md)
- [UpgradeHandler](./upgrade-handler.md)
- [Interceptor](./interceptor.md)
