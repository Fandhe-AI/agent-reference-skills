# RouterStreamingExt

`Router` にストリーミング応答（`StreamingResponse`）のルートを直接登録する拡張 trait（v0.8.0 で追加）。自作の `Handler` で `Router` を包まずに使える。sealed（外部実装不可）。

## Signature / Usage

```rust
use fandhe_backend_core::{RouterStreamingExt, StreamingResponse};
use fandhe_backend_routes::Router;

let router = Router::new()
    .route_streaming("GET", "/events", |_head, _body| {
        let (response, writer) = StreamingResponse::channel(200, Some("text/event-stream"), 4);
        tokio::spawn(async move {
            writer.send(b"data: hello\n\n".to_vec()).await.ok();
            writer.finish().await.ok();
        });
        response
    })
    .route_param_streaming("GET", "/logs/{id}", |_head, params, _body| {
        let (response, writer) = StreamingResponse::channel(200, Some("text/plain"), 4);
        let id = params.get("id").unwrap_or("").to_owned();
        tokio::spawn(async move {
            writer.send(id.into_bytes()).await.ok();
            writer.finish().await.ok();
        });
        response
    })
    .unwrap();
```

## Options / Props

| Name | Returns | Description |
|------|---------|-------------|
| `route_streaming(method, path, handler)` | `Self` | 静的パス。`handler: Fn(&RequestHead, &[u8]) -> StreamingResponse` |
| `try_route_streaming(method, path, handler)` | `Result<Self, RoutePathError>` | 検査付き版（`Router::try_route` と同じ検査） |
| `route_param_streaming(method, pattern, handler)` | `Result<Self, RoutePatternError>` | `{name}`・末尾 `{*name}`。`handler: Fn(&RequestHead, &PathParams<'_>, &[u8]) -> StreamingResponse` |

## Notes

- ハンドラは同期で `StreamingResponse` を返し、非同期処理は `tokio::spawn` した producer タスクが担う
- 通常のルートと同じ表に入る。静的 → パラメータ（登録順）の優先順位、`HEAD` の `GET` 委譲、405 の `Allow`、`options_fallback`、`merge` の重複検出、同じ (method, path) の後勝ちは種類をまたいで働く。`fallback` はストリーミングにできない
- `Router` を包む独自の `Handler` は `handle_streaming` も内側へ委譲する。委譲しないとストリーミングルートの要求は `Router::dispatch` が 500 にする。`respond` も委譲すると解決が 1 回になる（[Handler](./handler.md)）
- Migration (v0.7 → v0.8): ストリーミングルートを登録した `Router` を包む `Handler` は `handle_streaming` の委譲が必要
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/server.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Handler](./handler.md)
- [StreamingResponse / BodyWriter](./streaming-response.md)
- [Router](../routes/router.md)
