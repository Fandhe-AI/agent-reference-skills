# Handler

リクエストに対する最終応答を生成する、コアが公開する既定ハンドラ拡張点。4 拡張点（`Middleware` / `UpgradeHandler` / `RequestGate` / `Interceptor`）とは別枠で、ルーティング結果を最終応答へ変換する差し込み口。

## Signature / Usage

```rust
use fandhe_backend_core::{Handler, HandlerResponse, StreamingResponse, Diagnostics};
use fandhe_backend_http::request::RequestHead;
use fandhe_backend_routes::HandlerFuture;

pub trait Handler: Send + Sync {
    fn handle(&self, head: &RequestHead, body: &[u8]) -> HandlerFuture;

    fn handle_streaming(&self, head: &RequestHead, body: &[u8]) -> Option<StreamingResponse> {
        None
    }

    fn respond(
        &self,
        head: &RequestHead,
        body: &[u8],
        diagnostics: &dyn Diagnostics,
    ) -> HandlerResponse {
        match self.handle_streaming(head, body) {
            Some(streaming) => HandlerResponse::Streaming(streaming),
            None => HandlerResponse::Buffered(self.handle(head, body)),
        }
    }

    fn handle_exempt_preflight(&self, head: &RequestHead) -> Option<HandlerFuture> {
        None
    }
}
```

`Router` を包むハンドラは全経路を内側へ委譲する:

```rust
use fandhe_backend_core::{Diagnostics, Handler, HandlerResponse, StreamingResponse};
use fandhe_backend_http::request::RequestHead;
use fandhe_backend_routes::{HandlerFuture, Router};

struct Wrapped(Router);

impl Handler for Wrapped {
    fn handle(&self, head: &RequestHead, body: &[u8]) -> HandlerFuture {
        self.0.handle(head, body)
    }
    fn handle_streaming(&self, head: &RequestHead, body: &[u8]) -> Option<StreamingResponse> {
        self.0.handle_streaming(head, body)
    }
    fn respond(
        &self,
        head: &RequestHead,
        body: &[u8],
        diagnostics: &dyn Diagnostics,
    ) -> HandlerResponse {
        self.0.respond(head, body, diagnostics)
    }
    fn handle_exempt_preflight(&self, head: &RequestHead) -> Option<HandlerFuture> {
        self.0.handle_exempt_preflight(head)
    }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `handle(head, body)` | `-> HandlerFuture` | 応答を組み立てる future（必須実装） |
| `handle_streaming(head, body)` | `-> Option<StreamingResponse>` | chunked ストリーミングの opt-in。既定 `None` |
| `respond(head, body, diagnostics)` | `-> HandlerResponse`（v0.8.0 で追加） | コアが応答を作るときに呼ぶ唯一の入口。既定は `handle_streaming` → `handle` |
| `handle_exempt_preflight(head)` | `-> Option<HandlerFuture>`（v0.7.0 で追加） | 認証ゲートが免除した CORS プリフライトの受け口。既定 `None`（コアは 403） |

`HandlerResponse`（`#[non_exhaustive]`）: `Buffered(HandlerFuture)` / `Streaming(StreamingResponse)`。

## Notes

- `handle` は async 契約。4 拡張点は同期のままの非対称設計
- 認証を免除されたプリフライトは認証されていない。`handle` には渡らないので、独自実装はプリフライトへの応答だけを行う。`Router` の実装は `options_fallback` だけを呼ぶ
- `handle_streaming` の期限・上限は [StreamingResponse](./streaming-response.md)
- ハンドラ内 panic は接続単位のタスク内に閉じ込められる
- Migration (v0.7 → v0.8): ストリーミングルートを持つ `Router` を包む独自ハンドラは `handle_streaming` も委譲する（`respond` も推奨）。[RouterStreamingExt](./router-streaming.md)
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/server.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Server](./server.md)
- [RouterStreamingExt](./router-streaming.md)
- [StreamingResponse / BodyWriter](./streaming-response.md)
- [Handler Types (HandlerFuture)](../routes/handler-types.md)
